"""POST /api/cases/{case}/acts: every analyst act is minted by the server under the
session's identity, passes the same door as a corpus row, lands in one transaction
and reaches a second tab through a notice alone. Each check claims coverage of a
mechanism on the corpus, never the correctness of an identity (design gate 3)."""

from __future__ import annotations

import json
import uuid
import xml.etree.ElementTree as ET

from app import config
from app.http import acts, routes
from app.model import svg
from app.store import door, ingest
from app.store.project import Projector, selector_node_id
from app.tests.helpers import CASE, eid_of, files_digest
from app.tests.served import FOCUS, Client, open_case, stream_collect, stream_open

API = f"/api/cases/{CASE}"
ACTS = f"{API}/acts"
HANDLE_CLAIM = "94746128-88d7-58f3-8e87-31794f06cd25"
UNVERIFIED_CLAIM = "dcedb60a-37bb-592d-811e-c7e540569735"
ITEM_TWO = "e7abb53a-40bb-584c-99ce-619c8d4e1667"
REFERENCED_SECOND = "584e2e90-328f-537c-9f00-5527f9dab8c2"
REFERENCED_THIRD = "33c6ba89-16a7-5a0e-8e6d-540e4290a3fa"
SAME_ENTITY_LINK = "1de4148d-e492-5bf6-8124-c02167dc8236"


def _client(ctx, local_acts: bool = True) -> Client:
    """A served corpus copy. LOCAL_ACTS is set in memory so the mechanism can be
    exercised on LOCAL; the shipped value is False (reading APP-R31)."""
    ctx.mp.setattr(config, "LOCAL_ACTS", local_acts)
    c = Client(ctx)
    c.login()
    return c


# -- on LOCAL an act lands nowhere until the operator sets LOCAL_ACTS ------------------------------


def check_local_acts_refuse_until_decided(ctx):
    assert config.LOCAL_ACTS is False, "the shipped value admits acts to LOCAL before the operator decided"
    c = _client(ctx, local_acts=False)
    before = files_digest(c.root)
    r = c.send("POST", ACTS, {"act": "VERIFY", "target": UNVERIFIED_CLAIM, "in_course_of": "pivot_motivation"})
    assert r.status == 403 and r.json()["refused"] == "ACT_LOCAL_PENDING_DECISION", r.body
    assert "APP-R31" in r.json()["text"]
    assert files_digest(c.root) == before, "an act landed on LOCAL before the operator decided"


def break_local_acts_flag_ignored(ctx):
    ctx.mp.setattr(ingest, "local_acts_enabled", lambda: True)


def test_local_acts_refuse_until_decided(ctx):
    check_local_acts_refuse_until_decided(ctx)


def _node(c: Client, node_id: str) -> dict:
    r = c.get(f"{API}/node/{node_id}")
    assert r.status == 200, r.body
    return r.json()


# -- a VERIFY lands through the door and a second tab learns of it by a notice alone --------------


def check_verify_lands_and_notifies_a_second_tab(ctx):
    c = _client(ctx)
    before = files_digest(c.root)
    node = selector_node_id(UNVERIFIED_CLAIM)
    assert _node(c, node)["claims"][0]["review"].startswith("unreviewed"), "the corpus claim is already reviewed"
    sock, _head, rest = stream_open(c, f"{API}/notices")
    r = c.send("POST", ACTS, {"act": "VERIFY", "target": UNVERIFIED_CLAIM, "in_course_of": "pivot_motivation"})
    assert r.status == 201, r.body
    out = r.json()
    assert uuid.UUID(out["recorded"]) and out["act"] == "VERIFY" and out["landed"] == 1
    assert out["consequence"].startswith("verified analyst-example"), out["consequence"]
    frames = stream_collect(sock, rest, 1.5)
    assert any("data: " in f for f in frames), "the second tab received no notice of the act"
    assert files_digest(c.root) != before, "the act changed no file of the store"
    assert _node(c, node)["claims"][0]["review"].startswith("verified analyst-example"), "the review did not project"
    s = open_case(c.root)
    try:
        row = s.conn.execute("SELECT producer, event_type, event_subtype FROM event_skeleton WHERE event_id = ?", (out["recorded"],)).fetchone()
        assert row is not None and tuple(row) == ("analyst-example", "ADJUDICATE_EVENT", "VERIFY")
    finally:
        s.close()


def break_acts_handler_records_nothing(ctx):
    def silent(app, params, query, body):
        return routes.json_response({"recorded": str(uuid.uuid4()), "act": body["act"], "landed": 1,
                                     "consequence": "verified analyst-example"}, status=201)

    ctx.mp.setitem(routes.HANDLERS, "acts", silent)


def test_verify_lands_and_notifies_a_second_tab(ctx):
    check_verify_lands_and_notifies_a_second_tab(ctx)


# -- the model's refusals reach the interface with their codes, and nothing is written -------------


def _cluster_body(members, seams, band="likely", **extra) -> dict:
    body = {"act": "CLUSTER", "members": members, "member_seams": seams, "band": band, "basis_claims": [HANDLE_CLAIM]}
    body.update(extra)
    return body


def check_model_refusals_reach_the_interface(ctx):
    c = _client(ctx)
    before = files_digest(c.root)
    cases = [
        (_cluster_body([FOCUS], {FOCUS: ["h"]}), "CLUSTER_MEMBERS_INSUFFICIENT"),
        (_cluster_body([FOCUS, REFERENCED_SECOND], {FOCUS: ["h"], REFERENCED_SECOND: ["e"]}, band="almost_certain"), "BAND_UNSUPPORTED"),
        (_cluster_body([FOCUS, REFERENCED_SECOND], {FOCUS: ["k"], REFERENCED_SECOND: ["k"]}), "RATIONALE_NOTE_MISSING"),
        ({"act": "VERIFY", "target": eid_of("identity-cluster-possible"), "in_course_of": "citation"}, "LINEAGE_PARENT_TYPE_INVALID"),
    ]
    for body, code in cases:
        r = c.send("POST", ACTS, body)
        assert r.status == 422, (code, r.status, r.body)
        out = r.json()
        assert out["refused"] == "ACT_REFUSED_BY_MODEL" and code in out.get("detail", ""), (code, out)
    ctx.mp.setattr(c.app, "analyst", "connector-example")
    r = c.send("POST", ACTS, {"act": "NOTE", "target": HANDLE_CLAIM, "text": "a note under a connector's name"})
    assert r.status == 422 and "PRODUCER_NOT_ALLOWED" in r.json().get("detail", ""), "a non-human producer minted an act"
    assert files_digest(c.root) == before, "a refused act wrote to the store"


def check_prose_in_a_closed_field_lands_nothing(ctx):
    """The model's half of a closed field. With the route's closure of in_course_of, entity_type,
    anchor_selector_type and band lifted, mint() still runs the model's validator before anything lands, so a
    VERIFY whose in_course_of is prose answers ACT_REFUSED_BY_MODEL and writes nothing (the P6 read's A6, refuted
    as stated by plainsight-9 on 2026-11-18, pinned here; amendment 9.32). The route's half is
    check_a_closed_field_is_refused_at_the_route (amendment 9.36)."""
    ctx.mp.setattr(acts, "CLOSED_FIELDS", {})
    c = _client(ctx)
    before = files_digest(c.root)
    r = c.send("POST", ACTS, {"act": "VERIFY", "target": UNVERIFIED_CLAIM, "in_course_of": "checked it against the archive"})
    out = r.json()
    assert (r.status, out.get("refused")) == (422, "ACT_REFUSED_BY_MODEL"), f"a prose in_course_of answered {r.status} {out}"
    assert "ENUM_VALUE_INVALID" in out.get("detail", ""), f"a prose in_course_of was refused for another reason: {out}"
    assert files_digest(c.root) == before, "a VERIFY whose in_course_of is prose wrote to the store"


def test_prose_in_a_closed_field_lands_nothing(ctx):
    check_prose_in_a_closed_field_lands_nothing(ctx)


def break_validator_removed(ctx):
    ctx.mp.setattr(door, "validate", lambda envs, stored, pol, humans: {})


# -- the route closes in_course_of, entity_type, anchor_selector_type and band to their tokens ------


NOT_IN_CASE = "00000000-0000-4000-8000-000000000000"


def check_a_closed_field_is_refused_at_the_route(ctx):
    """A value outside a closed field's tokens is BODY_REFUSED at the route, before the target or any row of the
    case is read: a VERIFY of an event the case does not hold answers BODY_REFUSED rather than EVENT_NOT_IN_CASE,
    a PROMOTE of an item it does not hold rather than its refusal of the target, and a CLUSTER with a member it does
    not hold rather than ACT_MEMBER_KIND_REFUSED; nothing is written (amendment 9.36, the narrower fix 9.27 names
    for in_course_of)."""
    c = _client(ctx)
    before = files_digest(c.root)
    promote = {"act": "PROMOTE", "target": ITEM_TWO, "entity_type": "PersonCandidate", "anchor_claim": UNVERIFIED_CLAIM}
    for key, body in (
        ("in_course_of", {"act": "VERIFY", "target": UNVERIFIED_CLAIM, "in_course_of": "checked it against the archive"}),
        ("in_course_of", {"act": "VERIFY", "target": NOT_IN_CASE, "in_course_of": "Citation"}),
        ("entity_type", dict(promote, entity_type="Person")),
        ("anchor_selector_type", dict(promote, anchor_selector_type="a handle, probably")),
        ("band", _cluster_body([FOCUS, REFERENCED_SECOND], {FOCUS: ["h"], REFERENCED_SECOND: ["h"]}, band="certain")),
        ("entity_type", dict(promote, target=NOT_IN_CASE, entity_type="Person")),
        ("band", _cluster_body([FOCUS, NOT_IN_CASE], {FOCUS: ["h"], NOT_IN_CASE: ["h"]}, band="certain")),
    ):
        r = c.send("POST", ACTS, body)
        out = r.json()
        assert (r.status, out.get("refused")) == (400, "BODY_REFUSED"), f"{key} outside its tokens answered {r.status} {out}"
        assert f"field {key} takes one of the tokens" in out.get("detail", ""), f"the refusal does not name {key}: {out}"
    assert files_digest(c.root) == before, "a closed field outside its tokens wrote to the store"
    r = c.send("POST", ACTS, {"act": "VERIFY", "target": UNVERIFIED_CLAIM, "in_course_of": "citation"})
    assert r.status == 201, f"a VERIFY in the course of a citation was refused: {r.body}"


def break_closed_fields_opened(ctx):
    ctx.mp.setattr(acts, "CLOSED_FIELDS", {})


def check_closed_fields_are_the_schemas(ctx):
    """The route's tokens are the schema's, read from the file the validator reads, so every token the model
    admits passes the route and no other does (amendment 9.36)."""
    defs = json.loads((config.REPO_ROOT / "schema" / "pse-event-0.1.schema.json").read_text(encoding="utf-8"))["$defs"]
    stated = {
        key: set(defs[name]["properties"][key]["enum"]) for key, name in (
            ("in_course_of", "payload_ADJUDICATE_EVENT_VERIFY"),
            ("entity_type", "payload_ADJUDICATE_EVENT_PROMOTE"),
            ("anchor_selector_type", "payload_ADJUDICATE_EVENT_PROMOTE"),
            ("band", "payload_IDENTITY_EVENT_CLUSTER"),
        )
    }
    assert {k: set(v) for k, v in acts.CLOSED_FIELDS.items()} == stated, "the route's closed tokens are not the schema's"
    for key, tokens in stated.items():
        for token in sorted(tokens):
            acts.check_closed_fields({key: token})


def break_closed_fields_hand_copied(ctx):
    copied = dict(acts.CLOSED_FIELDS, in_course_of=frozenset({"citation", "merge_basis"}))
    ctx.mp.setattr(acts, "CLOSED_FIELDS", copied)


def test_a_closed_field_is_refused_at_the_route(ctx):
    check_a_closed_field_is_refused_at_the_route(ctx)


def test_closed_fields_are_the_schemas(ctx):
    check_closed_fields_are_the_schemas(ctx)


def test_model_refusals_reach_the_interface(ctx):
    check_model_refusals_reach_the_interface(ctx)


# -- a CLUSTER draws brackets with per-member seams, and x revokes it ----------------------------


def check_cluster_minted_and_revoked(ctx):
    c = _client(ctx)
    seams = {FOCUS: ["h", "b"], REFERENCED_SECOND: ["b"]}
    r = c.send("POST", ACTS, _cluster_body([FOCUS, REFERENCED_SECOND], seams, note="the bio links to the account", proposals=[SAME_ENTITY_LINK]))
    assert r.status == 201, r.body
    recorded = r.json()["recorded"]
    s = open_case(c.root)
    try:
        node = s.conn.execute("SELECT * FROM node WHERE created_by_event_id = ?", (recorded,)).fetchone()
        assert node is not None and node["kind"] == "cluster", "no cluster node was projected"
        edges = {e["src_id"]: e["label"] for e in s.conn.execute("SELECT src_id, label FROM edge WHERE dst_id = ? AND kind = 'member_of'", (node["node_id"],))}
        assert edges == {FOCUS: "h,b", REFERENCED_SECOND: "b"}, edges
        env = s.conn.execute("SELECT parents_json FROM event_skeleton WHERE event_id = ?", (recorded,)).fetchone()
        assert HANDLE_CLAIM in env["parents_json"] and SAME_ENTITY_LINK in env["parents_json"], "the accepted proposal is not in the cluster's lineage"
    finally:
        s.close()
    described = _node(c, node["node_id"])["node"]
    assert described["kind"] == "cluster" and not described["revoked"]
    r = c.send("POST", ACTS, {"act": "REVOKE", "target": recorded, "reason": "a member was shown to be a namesake"})
    assert r.status == 201, r.body
    assert _node(c, node["node_id"])["node"]["revoked"], "the revoked cluster is not struck"
    r = c.send("POST", ACTS, {"act": "REVOKE", "target": recorded, "reason": "again"})
    assert r.status == 409 and r.json()["refused"] == "ACT_TARGET_ALREADY_REVOKED"


def break_cluster_projection_removed(ctx):
    ctx.mp.setattr(Projector, "_cluster", lambda self, env, p: None)


def test_cluster_minted_and_revoked(ctx):
    check_cluster_minted_and_revoked(ctx)


# -- on LOCAL an act lands only in a case the registry marks synthetic -----------------------------


def check_local_acts_only_in_a_synthetic_case(ctx):
    c = _client(ctx)
    s = open_case(c.root)
    try:
        s.conn.execute("UPDATE case_registry SET synthetic = 0 WHERE case_id = ?", (CASE,))
        s.conn.commit()
    finally:
        s.close()
    before = files_digest(c.root)
    r = c.send("POST", ACTS, {"act": "NOTE", "target": HANDLE_CLAIM, "text": "compare against item 2 before citing"})
    assert r.status == 403 and r.json()["refused"] == "ACT_LOCAL_SYNTHETIC_CASE_ONLY", r.body
    assert files_digest(c.root) == before, "an act landed on a LOCAL case not marked synthetic"


def break_origin_rule_removed(ctx):
    ctx.mp.setattr(ingest, "origin_allowed", lambda store, case_id, origin: None)


def test_local_acts_only_in_a_synthetic_case(ctx):
    check_local_acts_only_in_a_synthetic_case(ctx)


# -- an act on a case the registry says is shredded is refused, and writes nothing (amendment 9.21) --


def check_act_refused_on_a_case_closed_to_writes(ctx):
    c = _client(ctx)
    s = open_case(c.root)
    try:
        s.conn.execute("UPDATE case_registry SET state = 'shredded' WHERE case_id = ?", (CASE,))
        s.conn.commit()
    finally:
        s.close()
    before = files_digest(c.root)
    r = c.send("POST", ACTS, {"act": "NOTE", "target": HANDLE_CLAIM, "text": "compare against item 2 before citing"})
    assert r.status == 409 and r.json()["refused"] == "CASE_CLOSED_TO_WRITES", r.body
    assert files_digest(c.root) == before, "an act landed in a case the registry says is shredded"


def break_held_case_rule_removed(ctx):
    ctx.mp.setattr(ingest, "closed_to_writes", lambda store, case_id: None)
    ctx.mp.setattr(ingest, "closed_under_lock", lambda conn, case_id: False)


def test_act_refused_on_a_case_closed_to_writes(ctx):
    check_act_refused_on_a_case_closed_to_writes(ctx)


def check_workspace_put_refused_on_a_case_closed_to_writes(ctx):
    c = _client(ctx)
    s = open_case(c.root)
    try:
        s.conn.execute("UPDATE case_registry SET state = 'shred_failed' WHERE case_id = ?", (CASE,))
        s.conn.commit()
    finally:
        s.close()
    before = files_digest(c.root)
    r = c.send("PUT", f"/api/kv/{CASE}/web", {"hops": 2})
    assert r.status == 409 and r.json()["refused"] == "CASE_CLOSED_TO_WRITES", r.body
    assert files_digest(c.root) == before, "a workspace key was written into a case whose shred failed"


def break_write_route_rule_removed(ctx):
    ctx.mp.setattr(ingest, "closed_to_writes", lambda store, case_id: None)


def test_workspace_put_refused_on_a_case_closed_to_writes(ctx):
    check_workspace_put_refused_on_a_case_closed_to_writes(ctx)


# -- IGNORE needs a reason only when the target is load-bearing (design 4.4) -----------------------


def check_ignore_reason_rule(ctx):
    c = _client(ctx)
    r = c.send("POST", ACTS, {"act": "IGNORE", "target": HANDLE_CLAIM})
    assert r.status == 400 and r.json()["refused"] == "ACT_REASON_REQUIRED", "a basis claim of a live cluster was ignored without a reason"
    assert "live cluster" in r.json().get("detail", "")
    r = c.send("POST", ACTS, {"act": "IGNORE", "target": HANDLE_CLAIM, "reason": "the cluster rests on the other member"})
    assert r.status == 201, r.body
    r = c.send("POST", ACTS, {"act": "IGNORE", "target": ITEM_TWO})
    assert r.status == 201, "an item supporting nothing needed a reason"
    assert r.json()["consequence"].startswith("ignored by analyst-example")


def break_ignore_rule_removed(ctx):
    ctx.mp.setattr(acts, "ignore_needs_reason", lambda conn, case_id, target, analyst: None)


def test_ignore_reason_rule(ctx):
    check_ignore_reason_rule(ctx)


# -- PROMOTE makes an entity once, and an Account never anchors on a handle ------------------------


def check_promote_item_to_entity(ctx):
    c = _client(ctx)
    body = {"act": "PROMOTE", "target": ITEM_TWO, "entity_type": "PersonCandidate", "anchor_claim": UNVERIFIED_CLAIM}
    r = c.send("POST", ACTS, body)
    assert r.status == 201, r.body
    recorded = r.json()["recorded"]
    s = open_case(c.root)
    try:
        node = s.conn.execute("SELECT * FROM node WHERE created_by_event_id = ?", (recorded,)).fetchone()
        assert node is not None and node["kind"] == "entity" and node["entity_type"] == "PersonCandidate"
        assert node["anchor_selector_type"] == "handle" and node["anchor_vouched"] == 1, dict(node)
    finally:
        s.close()
    r = c.send("POST", ACTS, body)
    assert r.status == 409 and r.json()["refused"] == "ACT_TARGET_ALREADY_PROMOTED", "an item was promoted twice"
    r = c.send("POST", ACTS, {"act": "REVOKE", "target": recorded, "reason": "promoted the wrong item"})
    assert r.status == 201, r.body
    r = c.send("POST", ACTS, dict(body, entity_type="Account"))
    assert r.status == 422 and "SELECTOR_ANCHOR_PROHIBITED" in r.json().get("detail", ""), "an Account anchored on a handle"


def break_promoted_check_removed(ctx):
    ctx.mp.setattr(acts, "promoted_by", lambda conn, case_id, item_event: None)


def test_promote_item_to_entity(ctx):
    check_promote_item_to_entity(ctx)


# -- EXCLUDE, NOTE and QUESTION land; the body is a closed shape ---------------------------------


def check_exclude_notes_and_closed_body(ctx):
    c = _client(ctx)
    r = c.send("POST", ACTS, {"act": "EXCLUDE", "target": REFERENCED_THIRD, "basis": "the declared location contradicts the anchor", "based_on": [HANDLE_CLAIM]})
    assert r.status == 201, r.body
    assert _node(c, REFERENCED_THIRD)["node"]["kind"] == "candidate", "the excluded node is not struck in place"
    node = selector_node_id(HANDLE_CLAIM)
    r = c.send("POST", ACTS, {"act": "NOTE", "target": HANDLE_CLAIM, "text": "compare against item 2 before citing"})
    assert r.status == 201, r.body
    r = c.send("POST", ACTS, {"act": "QUESTION", "target": HANDLE_CLAIM, "text": "is the platform id stable across the rename"})
    assert r.status == 201, r.body
    texts = [a["text"] for a in _node(c, node)["adjudications"]]
    assert any(t.startswith("note by analyst-example") for t in texts) and any(t.startswith("question by analyst-example") for t in texts), texts
    before = files_digest(c.root)
    r = c.send("POST", ACTS, {"act": "NOTE", "target": HANDLE_CLAIM, "text": "x", "confidence": 0.9})
    assert r.status == 400 and r.json()["refused"] == "BODY_REFUSED", "an unknown key reached the door"
    r = c.send("POST", ACTS, {"act": "DELETE", "target": HANDLE_CLAIM})
    assert r.status == 400 and r.json()["refused"] == "ACT_UNKNOWN"
    r = c.send("POST", ACTS, {"act": ["NOTE"], "target": HANDLE_CLAIM, "text": "x"})
    assert r.status == 400 and r.json()["refused"] == "ACT_UNKNOWN", "a non-string act was not refused as unknown"
    r = c.send("POST", ACTS, {"act": "NOTE", "target": HANDLE_CLAIM, "text": "y" * (acts.TEXT_MAX + 1)})
    assert r.status == 400 and r.json()["refused"] == "BODY_REFUSED"
    r = c.send("POST", ACTS, {"act": "NOTE", "target": HANDLE_CLAIM, "text": "z"}, cookie=False)
    assert r.status == 403 and r.json()["refused"] == "TOKEN_REFUSED"
    assert files_digest(c.root) == before, "a refused body wrote to the store"


def break_closed_keys_removed(ctx):
    ctx.mp.setattr(acts, "check_keys", lambda body, act: acts.ACTS[act])


def test_exclude_notes_and_closed_body(ctx):
    check_exclude_notes_and_closed_body(ctx)


# -- prose XML forbids still draws the web; a lone surrogate is refused (the audit of 2026-11-26) -----


def check_prose_xml_forbids_keeps_the_web_drawn(ctx):
    c = _client(ctx)
    r = c.send("POST", ACTS, {"act": "EXCLUDE", "target": REFERENCED_THIRD, "basis": "x\u000by", "based_on": [HANDLE_CLAIM]})
    assert r.status == 201, r.body
    drawn = []
    for focus in (REFERENCED_THIRD, FOCUS):
        r = c.get(f"{API}/web.svg?focus={focus}&hops=2")
        assert r.status == 200, r.body
        try:
            root = ET.fromstring(r.body)
        except ET.ParseError as e:
            raise AssertionError(f"web.svg at {focus} is not well-formed, so the page refuses the whole web: {e}") from None
        drawn += ["".join(t.itertext()) for t in root.iter() if t.tag.rsplit("}", 1)[-1] == "text"]
    assert any("x\ufffdy" in t for t in drawn), "the basis is not drawn with U+FFFD in place of the control character"


def break_xml_legal_removed(ctx):
    ctx.mp.setattr(svg, "_legal", lambda text: text)


def test_prose_xml_forbids_keeps_the_web_drawn(ctx):
    check_prose_xml_forbids_keeps_the_web_drawn(ctx)


def check_lone_surrogate_refused_before_the_door(ctx):
    c = _client(ctx)
    before = files_digest(c.root)
    for body in (
        {"act": "NOTE", "target": HANDLE_CLAIM, "text": "\ud800"},
        {"act": "EXCLUDE", "target": REFERENCED_THIRD, "basis": "x\udfffy", "based_on": [HANDLE_CLAIM]},
    ):
        r = c.send("POST", ACTS, body)
        assert r.status == 400 and r.json()["refused"] == "BODY_REFUSED", (r.status, r.body)
    assert files_digest(c.root) == before, "a refused body wrote to the store"
    r = c.send("POST", ACTS, {"act": "NOTE", "target": HANDLE_CLAIM, "text": "a paired \U0001f600 lands"})
    assert r.status == 201, r.body


def break_surrogate_check_removed(ctx):
    def before_the_fix(body, key):
        value = body.get(key)
        if not isinstance(value, str) or not value.strip() or len(value) > acts.TEXT_MAX:
            raise acts.Refusal("BODY_REFUSED", f"route: acts, field {key}")
        return value.strip()

    ctx.mp.setattr(acts, "_text", before_the_fix)


def test_lone_surrogate_refused_before_the_door(ctx):
    check_lone_surrogate_refused_before_the_door(ctx)


CONTROLS = [
    ("the LOCAL_ACTS flag ignored", check_local_acts_refuse_until_decided, break_local_acts_flag_ignored),
    ("the model's validator removed, a prose in_course_of", check_prose_in_a_closed_field_lands_nothing, break_validator_removed),
    ("the route's closed fields opened", check_a_closed_field_is_refused_at_the_route, break_closed_fields_opened),
    ("the route's closed tokens hand-copied short", check_closed_fields_are_the_schemas, break_closed_fields_hand_copied),
    ("the acts handler records nothing", check_verify_lands_and_notifies_a_second_tab, break_acts_handler_records_nothing),
    ("the validator removed", check_model_refusals_reach_the_interface, break_validator_removed),
    ("the cluster projection removed", check_cluster_minted_and_revoked, break_cluster_projection_removed),
    ("the origin rule removed", check_local_acts_only_in_a_synthetic_case, break_origin_rule_removed),
    ("the ignore reason rule removed", check_ignore_reason_rule, break_ignore_rule_removed),
    ("the already-promoted check removed", check_promote_item_to_entity, break_promoted_check_removed),
    ("the closed-key check removed", check_exclude_notes_and_closed_body, break_closed_keys_removed),
    ("the SVG writer's XML-legal mapping removed", check_prose_xml_forbids_keeps_the_web_drawn, break_xml_legal_removed),
    ("the lone-surrogate check removed", check_lone_surrogate_refused_before_the_door, break_surrogate_check_removed),
    ("the door's held-case rule removed", check_act_refused_on_a_case_closed_to_writes, break_held_case_rule_removed),
    ("the write routes' held-case rule removed", check_workspace_put_refused_on_a_case_closed_to_writes, break_write_route_rule_removed),
]
