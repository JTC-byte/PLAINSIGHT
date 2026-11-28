#!/usr/bin/env python3
"""The aggregator. One authoritative gate list, and an honest pending set.

`ZMeta/zmeta-spec/tools/validate_conformance.py` keeps `KERNEL_GATE_CHECKS` as
the single list its `--kernel-gate` flag expands to, so a new sub-check joins the
gate in one place instead of in every document that quotes the command. That is
the pattern carried here.

One thing is added, because this repository is at a different stage. ZMeta's
checks all exist. Seven of PLAINSIGHT's thirty-three entries do not pass as
checks: four refuse as UNRATIFIED, one is STUB and two are PENDING, because the
artifacts or stamps they read do not exist. **A check that is not implemented is reported as PENDING and
never as a pass.** The failure this prevents is the one the program has already
measured once: the Wave 0 `tools/validate_retention.py` was wired into the
pre-commit hook and returned 0 while checking nothing, and it stayed harmless
only because it said so on every run. An aggregator that counted it as green
would have converted a known gap into a silent one. Step 8 replaced that stub
with a tool that reads the tree, and the state stayed in the list because the
next stub is easier to declare than to notice. Two were recorded and never
declared: `tools/validate_ontology.py --matchers` and `--corpus` printed DEFERRED
and exited 0, the handoff and `CONFORMANCE.md` recorded `--corpus` and
`docs/THE-GAMEPLAN.md` recorded `--matchers`, and nothing called either until
2026-09-28, when both joined the list as STUB. On 2026-11-02 `--corpus` was built
and moved to IMPLEMENTED, and the structural half of `--matchers` was built with
its entry left STUB for the maintainer's decision; the default mode runs the
same structural checks, so their refusals reach the IMPLEMENTED ontology entry.

Twelve self-tests are entries of their own, IMPLEMENTED: six as of
2026-09-28, the doctrine gate's and the pin-of-record reader's as of
2026-10-01, the divergence register's as of Step 9, the manifest
validator's and the connector conformance runner's as of Step 12, and the
push rule's as of 2026-11-12.
`tools/validate.py` runs its own inside the schema entry. A
self-test breaks the governed artifact in memory and asserts each break is
refused, which is the test design gate 1 asks for. Before that date only the
hygiene self-test and the one inside `tools/validate.py --kernel` ran on any
automated path, and a layer-model self-test that exited 1 read as green for two
sessions because no path ran it.

A fourth state joined the list at Step 8, because two mechanisms landed that are
implemented and refuse. `policy/subject-authorization.yaml`,
`policy/retention.yaml` and the two conformance artifacts beside them are Class F
and carry no dated row in `doctrine/DOCTRINE_STATUS.md`, and an unratified
criterion refuses rather than permits. **An UNRATIFIED entry runs its command and
asserts the refusal.** Exit 1 is the state the entry describes. Exit 2 means a
governed input could not be read, or, for the two tools behind these entries since
2026-11-28, that the check crashed, which is a failure of the tool rather than the
state, so it is reported as one. Exit 0 means the entry itself is now wrong,
because the check permits and the list still says it refuses, and that is refused
as a gate-list inconsistency. The inversion is what keeps a designed refusal
distinguishable from a broken tree, which is the distinction the PENDING rule
protects at the other end.

Exit codes: 0 every implemented check passed and every unratified check refused,
1 an implemented check failed, 2 the gate list itself is inconsistent with the
tree.
"""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PY = sys.executable

IMPLEMENTED = "implemented"
STUB = "stub"
PENDING = "pending"
UNRATIFIED = "unratified"

#: THE ONE AUTHORITATIVE GATE LIST.
#:
#: A new check joins the gate here and nowhere else. Every entry is
#: (token, argv, state, note). `note` on a pending entry names the step that
#: delivers it, so the gap is a scheduled gap rather than an unexplained one.
#: `note` on an unratified entry names what the check reads and which artifact
#: has no dated row, so the refusal is a state an operator can clear rather than
#: a failure somebody has to diagnose.
#:
#: A token is the token the tool itself declares to `tools/gate_log.py`, so the
#: telemetry in `make gate-telemetry` and the list below name the same thing.
#: `tools/validate_retention.py` declares one token per mode and
#: `tools/validate_authorization.py` declares one for the tool, and the entries
#: follow each tool rather than imposing one shape on both.
#:
#: The self-test and stub entries are the exception, because no tool records a
#: run under their tokens. Each takes its tool's token with the mode appended.
#: Ten of the twelve self-tests record nothing to telemetry. The cast and
#: authorization self-tests record under the entry's own token since
#: 2026-10-01; until then they recorded under the tool's token, so each run
#: counted in that gate's telemetry as a run of the gate.
KERNEL_GATE = (
    (
        "doctrine",
        [PY, "tools/validate_doctrine.py", "--quiet"],
        IMPLEMENTED,
        "criterion definitions, stamps, cross-references, and the pin of record, and since 2026-11-27 each "
        "criterion's marker against the Ratified table in both directions",
    ),
    (
        "hygiene",
        [PY, "tools/validate_hygiene.py", "--quiet"],
        IMPLEMENTED,
        "voice, table structure, citations against the artifact register, caps, the handoff's tense, since "
        "2026-11-26 a key written twice in one mapping of any tracked YAML file, and since 2026-11-27 a citation "
        "into a sibling repository read where it leads from the main checkout, and since 2026-11-28 every "
        "action a workflow names pinned to a commit with its release beside it",
    ),
    (
        "doctrine-self-test",
        [PY, "tools/validate_doctrine.py", "--self-test", "--quiet"],
        IMPLEMENTED,
        "--self-test. Plants each defect the gate's docstring names, among them "
        "deleting SS-1's own row, which the Ratified range row shadowed until "
        "2026-10-01, and asserts each is refused",
    ),
    (
        "pin-of-record-self-test",
        [PY, "tools/pin_of_record.py", "--self-test", "--quiet"],
        IMPLEMENTED,
        "--self-test. Reads planted pins through the one reader the doctrine, "
        "authorization and retention gates share, and asserts each reads as its "
        "READINGS state: an entry row never stamps a whole artifact, a date inside "
        "words or a stamp for an absent file stamps nothing, and the contract is "
        "stamped by its sections 5 and 12",
    ),
    (
        "hygiene-self-test",
        [PY, "tools/validate_hygiene.py", "--self-test", "--quiet"],
        IMPLEMENTED,
        "--self-test. Plants each pre-commit-tense word in a handoff line, asserts "
        "each is refused, and passes one clean sample; since 2026-11-26 also plants an em dash, four keys "
        "written twice and a text the repeat check cannot read, passes one key in two mappings and a merge key, "
        "and asserts the governed set reaches the "
        "Markdown beside the code",
    ),
    (
        "layer-model",
        [PY, "tools/validate_layer_model.py", "--quiet"],
        IMPLEMENTED,
        "the nine types, discriminators, denylists, lineage, producer authority, "
        "strata, and the D5 parent on RUN_START",
    ),
    (
        "layer-model-self-test",
        [PY, "tools/validate_layer_model.py", "--self-test", "--quiet"],
        IMPLEMENTED,
        "--self-test. Breaks the layer model in memory and asserts each break is "
        "refused by its expected code, or by that code and a stated cascade. This "
        "is the self-test that exited 1 for two sessions while every path read green",
    ),
    (
        "cast",
        [PY, "tools/validate_cast.py", "--placeholder-scan", "--quiet"],
        IMPLEMENTED,
        "the checkable half of SS-3, the confuser pair, the partition, the seal, "
        "and no filled value while unsealed",
    ),
    (
        "cast-self-test",
        [PY, "tools/validate_cast.py", "--self-test", "--quiet"],
        IMPLEMENTED,
        "--self-test. Plants each designed defect in the cast draft in memory, among "
        "them a filled handle, a seal with no hash, and a confuser on the linked "
        "domain, and asserts each is refused, against the file as loaded and "
        "against a sealed copy, so sealing the cast does not turn it red",
    ),
    (
        "telemetry",
        [PY, "tools/tests/test_gate_log.py"],
        IMPLEMENTED,
        "HY-1 and RT-19 exercised against tools/gate_log.py: never the matched "
        "value, no widened record, the TTL on write and on read, and a gate a "
        "crashed recorder cannot block",
    ),
    (
        "retention-repo-scan",
        [PY, "tools/validate_retention.py", "--repo-scan", "--quiet"],
        IMPLEMENTED,
        "RT-15, and D-001 closed at Step 8. Every tracked file in the working "
        "tree read for a filled selector in its typed form, or as a type beside "
        "a value in a JSON line, a .json file or a .yaml file, against thirteen "
        "shapes reconciled with ontology/selectors.yaml in both directions. "
        "Three of RT-15's four enforcement parts are in place: since Step 12 "
        "canary_subject_class is required by schema/connector-manifest.schema.json "
        "and declared on connectors/sherlock/manifest.yaml. The code the criterion "
        "names is not in the vocabulary, and git history is out of reach of any "
        "commit-time check. The pre-commit hook runs the same mode over the index",
    ),
    (
        "retention-self-test",
        [PY, "tools/validate_retention.py", "--self-test", "--quiet"],
        IMPLEMENTED,
        "--self-test. Breaks the retention policy, the shred round-trip fixture and "
        "the repository scan in memory and asserts each break is refused against "
        "the two designed refusals, including a filled selector that must refuse "
        "and its placeholder and exempted forms that must not",
    ),
    (
        "schema",
        [PY, "tools/validate.py", "--kernel", "--quiet"],
        IMPLEMENTED,
        "the generated schema, policy pack and corpora current against "
        "spec/layer-model.yaml; every must-pass event clean; every must-fail "
        "fixture refused for its expected code, and for that code alone where "
        "the model requires it; and the runner's own self-test",
    ),
    (
        "ontology",
        [PY, "tools/validate_ontology.py", "--quiet"],
        IMPLEMENTED,
        "the closed selector vocabulary: required fields, the constraint rule, "
        "anchor agreement with the entity types, prohibitions, matchers, and "
        "the code vocabulary reconciled against the layer model. Since 2026-11-02 "
        "also the structural matcher checks O-M1 to O-M3, so a refusal of theirs "
        "fails here while the ontology-matchers entry is STUB",
    ),
    (
        "ontology-self-test",
        [PY, "tools/validate_ontology.py", "--self-test", "--quiet"],
        IMPLEMENTED,
        "--self-test. Breaks the selector registry in memory and asserts each break "
        "is refused, among them an eighth entity type, an unscored matcher permitted "
        "as an identity basis, and a registry that stops declaring itself closed. "
        "Since 2026-11-02 it also plants each --corpus and --matchers code in "
        "in-memory copies of the corpora, the registry and the connector sources, "
        "and requires the unplanted corpora clean; plants the O-M codes again "
        "through the default mode; plants an unreadable corpus and an empty site "
        "list; and fails a plant whose refusal offers a gate-state move",
    ),
    (
        "ontology-matchers",
        [PY, "tools/validate_ontology.py", "--matchers"],
        STUB,
        "--matchers. Since 2026-11-02 the structural half runs: every library entry "
        "referenced and carrying a purpose and a note, calibrated and "
        "identity_basis_permitted false while the calibration file is absent, and "
        "every matcher id a connector names declared. Scoring stays deferred until "
        "the first matcher exists, because it needs labelled ground truth and ground "
        "truth needs a sealed cast, and the mode says so in its output. The entry "
        "stays STUB, so its exit code is not read, until the maintainer decides "
        "reading O-R6 in tools/validate_ontology.py; the ontology entry runs the "
        "same structural checks and its exit code is read",
    ),
    (
        "ontology-corpus",
        [PY, "tools/validate_ontology.py", "--corpus"],
        IMPLEMENTED,
        "--corpus, since 2026-11-02. Both conformance corpora read at every field "
        "spec/layer-model.yaml binds to the selector registry, context events "
        "included: every selector type a registry key, every value in its key's "
        "form with a lowercase platform token where the form is platform-bound, "
        "every must-fail row expecting SELECTOR_TYPE_UNREGISTERED refused here for "
        "it alone, and every registry key exercised by a must-pass row or declared "
        "unexercised in its note. The corpora hold whole-value placeholders, so the "
        "form check bites only on a value written with its separators (reading "
        "O-R1), and it reads no connector's output, so it is no rung 3 claim for a "
        "connector (reading O-R5)",
    ),
    (
        "authorization",
        [PY, "tools/validate_authorization.py", "--fixtures", "--quiet"],
        UNRATIFIED,
        "--fixtures. SS-4's nine-field record against the schema's closed "
        "property set, SS-5's three differential fixtures, the gate value, "
        "basis, relation and disposition enums reconciled against rank 3, the "
        "register in both directions, and SS-14's stamp read. It refuses because "
        "paths SS-14 item 6 names carry no dated row, seven of the nine on "
        "2026-09-28, so no run may execute. Its self-test is the next entry",
    ),
    (
        "authorization-self-test",
        [PY, "tools/validate_authorization.py", "--self-test", "--quiet"],
        IMPLEMENTED,
        "--self-test. Breaks the gate corpus, the policy, the record shape and the "
        "pin of record in memory and asserts each break is refused, including a "
        "permit asserted under a stamp state missing a criterion, and since Step 10 "
        "plants dispatch sources and fixture allowlists for --dispatch-paths. It is "
        "green while --fixtures refuses, because it grades the checks rather than the stamps, "
        "with one exception: completing SS-14 item 6 leaves row 8 of "
        "conformance/gate/decisions.jsonl asserting a refusal that no longer "
        "arises, so the commit that completes the set edits that row too",
    ),
    (
        "authorization-dispatch-paths",
        [PY, "tools/validate_authorization.py", "--dispatch-paths", "--quiet"],
        UNRATIFIED,
        "--dispatch-paths, drafted at Step 10. Every Python file under runner/, "
        "connectors/ and app/, tracked or untracked, read for a site that constructs "
        "argv, runs a process, opens a connection, a listener or a subscription, starts "
        "a container, draws a credential, resolves a callable at run time or forges a "
        "Decision, each required to sit behind a permits check on a decision "
        "runner.subject_guard.evaluate() returned or to be listed in "
        "runner/dispatch_allowlist.yaml with a reason. It refuses because that "
        "allowlist, item 8 of SS-14 item 6, does not exist, so the bypass check has "
        "nothing to compare against; the drafted allowlist waits outside the tree for "
        "the operator. Its self-test cases run in the authorization self-test",
    ),
    (
        "subject-guard-tests",
        [PY, "runner/tests/test_subject_guard.py"],
        IMPLEMENTED,
        "Step 10. runner/subject_guard.py against SS-5, SS-8, SS-9, SS-10, SS-12 and "
        "SS-14 item 6: the live pin refuses a valid request at step 1, a present valid "
        "record unlocks no hard refusal, each of SS-5's three fields is read, values "
        "and sentences come from the compiled policy, no selector value escapes, and "
        "only a fully stamped fixture pin permits. Runs under pytest and as a script",
    ),
    (
        "app-tests",
        [PY, "-m", "pytest", "app", "-q", "--tb=short", "-p", "no:cacheprovider"],
        IMPLEMENTED,
        "Joined 2026-10-28, on the precedent SG-R15 set for subject-guard-tests. "
        "app/tests under pytest: the store and its triggers, the ingest door, the "
        "projections, rebuild and replay, the retention sweep's refusals, the loopback "
        "server, its routes, the egress guard and the notice stream, and the static "
        "front end, each over the must-pass corpus and claiming coverage rather than "
        "correctness. app/tests/test_controls.py runs the paired negative controls (509 since "
        "amendment 9.37 of 2026-11-28) "
        "inside the suite and fails it when a check stays green with its mechanism "
        "removed. --tb=short keeps a failure to its assertion line. It took 11 "
        "minutes 19 seconds on the Windows 11 workstation with Python 3.14.0 on "
        "2026-11-17, so it is on this path, in make test and in CI, and not in the "
        "pre-commit hook or make preflight (reading APP-R30). It runs with "
        "PLAINSIGHT_REQUIRE_NODE=1 (ENTRY_ENV), so a check that runs JavaScript fails "
        "rather than skips when node is not on PATH",
    ),
    (
        "authorization-disjointness",
        None,
        PENDING,
        "SS-20 and CR-1. The credential pool never exists on LOCAL under EG-4 "
        "and CR-4 and no pool inventory artifact exists anywhere, so the "
        "comparison against synthetic/CAST.md runs in ISOLATED once a pool is "
        "provisioned",
    ),
    (
        "retention-policy",
        [PY, "tools/validate_retention.py", "--policy", "--quiet"],
        UNRATIFIED,
        "--policy. RT-1's seven strata rows across five numbered levels plus "
        "telemetry, RT-2's subject-carrying fields against the surviving strata, "
        "the stamped durations, and RT-9's five verification checks with their "
        "false-pass guards. It refuses because policy/retention.yaml carries no "
        "dated row, which for a retention mechanism means the sweep refuses to "
        "run rather than running with an unratified TTL",
    ),
    (
        "retention-shred-roundtrip",
        [PY, "tools/validate_retention.py", "--shred-roundtrip", "--quiet"],
        UNRATIFIED,
        "--shred-roundtrip. conformance/retention/shred-roundtrip.yaml graded as "
        "a document: five checks, each once, each with its passing condition, "
        "the witness designated at first write, and check 1 asserting failure on "
        "the key. It proves the fixture is honest and proves nothing about a "
        "shred, because the store lands at Step 11. It refuses because the "
        "fixture carries no dated row",
    ),
    (
        "retention-finding",
        None,
        PENDING,
        "Step 11. RT-13's pre-close scan reads the case's selector set from a "
        "case store that does not exist, and EG-2 puts that store in ISOLATED. "
        "The mode ships and refuses rather than returning 0",
    ),
    (
        "divergence-register",
        [PY, "tools/validate_divergence_register.py", "--quiet"],
        IMPLEMENTED,
        "Step 9. spec/divergence-register.yaml against a JSON-pointer diff of "
        "schema/pse-event-0.1.schema.json and zmeta-event-1.0, read from "
        "../ZMeta/zmeta-spec and pinned by sha256: every pointer the diff produces "
        "covered once or listed identical, no stale pointer and both pins holding, "
        "dispositions from the closed five that fit the diff, complete entries citing "
        "the contract and every divergence its section 13.2 names, test_refs that "
        "resolve to a fixture touching what the entry names, the compatibility claim "
        "in no file of the tree, and the rendering current",
    ),
    (
        "divergence-register-self-test",
        [PY, "tools/validate_divergence_register.py", "--self-test", "--quiet"],
        IMPLEMENTED,
        "--self-test. Breaks the register, the two derived tables, the corpora and "
        "the tree in memory and asserts each of the six checks and the rendering "
        "check refuses by its own code, among them a deleted entry and a dangling "
        "test_ref, and that its scratch repository leaves the repository a "
        "worktree hook's GIT_DIR names untouched",
    ),
    (
        "connector-manifest",
        [PY, "tools/validate_manifest.py", "--all", "--quiet"],
        IMPLEMENTED,
        "Step 12. Every connectors/*/manifest.yaml against "
        "schema/connector-manifest.schema.json, the selector registry, both canaries, "
        "one refusal fixture per required input linted against "
        "conformance/connector-harness/fixture.schema.json, kind agreement, the SS-10 "
        "bystander declaration, the R7 stamp read through tools/pin_of_record.py, and since "
        "item 8 of the 10-28 list the command template and the adapter beside each manifest "
        "read for a write verb (SS-14 item 3, a shape check, MF-R19 to MF-R22; what it could not "
        "read is printed as NOT READ by a direct run and by the pre-commit hook, and not in this "
        "listing) and the must-fail manifests under "
        "conformance/connector-harness/must-fail/, each of which must refuse with the code its "
        ".expect names, in a folder the walk reads whole (SS-10, MF-R18). "
        "With zero manifests it validates none and passes on the two schemas checked "
        "against the draft 2020-12 metaschema and their copied enums reconciled "
        "(MF-R3); it is no claim about any connector",
    ),
    (
        "connector-manifest-self-test",
        [PY, "tools/validate_manifest.py", "--self-test", "--quiet"],
        IMPLEMENTED,
        "--self-test. Breaks a placeholder-only manifest in memory and its fixtures on a "
        "scratch disk outside the repository, and asserts each break is refused by its "
        "own code, among them an undeclared bystander block, a retain disposition, an "
        "emit at layer inference and a retention duration in lineage, that an "
        "unstamped R7 refuses and a stamped one permits, and that a file that is not "
        "YAML or is absent exits 2",
    ),
    (
        "connector-conformance",
        [PY, "tools/validate_connector_conformance.py", "--all", "--quiet"],
        IMPLEMENTED,
        "Step 12, rung 4 of CONFORMANCE.md section 3. Every connectors/<id>/: "
        "tools/validate_manifest.py's full mode first, then each fixture linted "
        "against conformance/connector-harness/fixture.schema.json, each cassette "
        "replayed through the adapter's parse and emit, every emitted event graded "
        "by tools/validate.py check_event, event_count asserted exactly, each "
        "refusal fixture refused with its code from the check of the input it "
        "withholds, the known negative yielding no hit in its stated class, the "
        "known positive yielding its hits, a vacuous pass refused, and invoke() "
        "refusing with no process or network call reached unless the gate "
        "permitted, run only when no dispatch site sits outside it. It refused while "
        "connectors/sherlock/manifest.yaml refused on reading SH-R5, until the "
        "platform_from_item move of 2026-10-28 (MF-R17), which the maintainer kept the same day. "
        "The live canaries are an operator act it never performs",
    ),
    (
        "connector-conformance-self-test",
        [PY, "tools/validate_connector_conformance.py", "--self-test", "--quiet"],
        IMPLEMENTED,
        "--self-test. Plants each defect in a scratch copy of connectors/sherlock "
        "outside the repository and asserts each is refused by its own code, among "
        "them a known negative altered to a hit, an event_count off by one, an "
        "emitted event carrying confidence, a filled value in a fixture and in a "
        "cassette, invoke reachable without a permit, a process call and a socket "
        "connect the static scan cannot resolve, a refusal fixture refused for the "
        "wrong reason, and an adapter that refuses everything",
    ),
    (
        "push-rule-self-test",
        [PY, "tools/push_rule.py", "--self-test", "--quiet"],
        IMPLEMENTED,
        "--self-test. Rule 1 of AGENTS.md section 5 as a mechanism: plants each "
        "refusal in memory, then pushes from a scratch repository through the real "
        ".githooks/pre-push into a scratch bare repository and asserts that a push "
        "naming no case, an absent case, a case naming another commit, a two-ref "
        "push whose case names one tip and a deletion the case names only inside "
        "a longer ref are refused, and that a case naming every tip admits. It "
        "contacts no network remote",
    ),
)


def _named_path(cmd: list[str]) -> tuple[str, bool]:
    """The path an entry's command names, and whether it exists. A script is
    argv[1] and must be a file; `python -m <module> <path>` names the path after
    the module, the directory pytest collects from, which must exist. An empty
    directory passes here and fails when it runs, because pytest exits 5 when it
    collects no test."""
    if len(cmd) > 1 and cmd[1] == "-m":
        named = next((a for a in cmd[3:] if not a.startswith("-")), "")
        return named or "no path after the module", bool(named) and (ROOT / named).exists()
    return cmd[1], (ROOT / cmd[1]).is_file()


#: The environment an entry runs with beyond the caller's own. The app-tests
#: entry sets PLAINSIGHT_REQUIRE_NODE=1, as CI's Application tests step does, so a
#: check that runs JavaScript fails rather than skips when node is not on PATH.
#: Without it the gate printed ok with every node-run check of
#: app/tests/test_showcase.py skipped, on the path make validate-kernel and every
#: local run take (the audit of 2026-11-26, C1-03). A plain pytest run of app/
#: still skips them without node, as that file's docstring says.
ENTRY_ENV = {"app-tests": {"PLAINSIGHT_REQUIRE_NODE": "1"}}


def run(argv: list[str], extra_env: dict[str, str] | None = None) -> tuple[int, str]:
    env = {**os.environ, **extra_env} if extra_env else None
    proc = subprocess.run(
        argv, cwd=ROOT, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace"
    )
    return proc.returncode, (proc.stdout or "") + (proc.stderr or "")


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description="Aggregate conformance gate.")
    ap.add_argument(
        "--kernel-gate",
        action="store_true",
        help="Run every implemented check in KERNEL_GATE. This is the single "
        "named form of the gate, so the battery is one stable token rather than "
        "a hand-copied list of commands.",
    )
    ap.add_argument(
        "--list",
        action="store_true",
        help="Print the gate list with each check's state and exit.",
    )
    args = ap.parse_args(argv)

    if args.list:
        for token, _, state, note in KERNEL_GATE:
            print(f"  {state.upper():12} {token:29} {note}")
        return 0

    if not args.kernel_gate:
        ap.error("nothing to do: pass --kernel-gate or --list")

    # The gate list must agree with the tree, in both directions.
    for token, cmd, state, _ in KERNEL_GATE:
        if state in (IMPLEMENTED, STUB, UNRATIFIED) and cmd is not None:
            named, present = _named_path(cmd)
            if not present:
                print(
                    f"REFUSED GATE_LIST_INCONSISTENT\n"
                    f"  where: {token}\n"
                    f"  what:  the gate list marks this {state} and names {named}, "
                    f"which does not exist, so the gate would fail for the wrong reason\n"
                    f"  moves: write the tool, or move the entry to {PENDING}",
                    file=sys.stderr,
                )
                return 2
        if state == UNRATIFIED and cmd is None:
            print(
                f"REFUSED GATE_LIST_INCONSISTENT\n"
                f"  where: {token}\n"
                f"  what:  marked unratified and carries no command, so nothing runs "
                f"and nothing asserts the refusal this entry claims\n"
                f"  moves: give the entry the argv that refuses, or mark it {PENDING} "
                f"with the step that delivers it",
                file=sys.stderr,
            )
            return 2
        if state == PENDING and cmd is not None:
            print(
                f"REFUSED GATE_LIST_INCONSISTENT\n"
                f"  where: {token}\n"
                f"  what:  marked pending but carries a command, which would run "
                f"while being reported as not implemented\n"
                f"  moves: mark it {IMPLEMENTED}, or drop the command",
                file=sys.stderr,
            )
            return 2

    failed: list[str] = []
    refusing: list[str] = []
    ran = stubbed = pending = 0

    for token, cmd, state, note in KERNEL_GATE:
        if state == PENDING:
            pending += 1
            print(f"  PENDING      {token:29} {note}")
            continue
        code, out = run(cmd, ENTRY_ENV.get(token))
        if state == STUB:
            stubbed += 1
            print(f"  STUB         {token:29} {note}")
            continue
        if state == UNRATIFIED:
            if code == 0:
                print(
                    f"REFUSED GATE_LIST_UNRATIFIED_PERMITTED\n"
                    f"  where: {token}\n"
                    f"  what:  the list marks this unratified and the check returned 0, "
                    f"so either the operator stamped the artifact and this entry still "
                    f"reports a refusal nobody would see, or the check permitted under an "
                    f"unratified criterion, which is the one thing the pin of record "
                    f"exists to stop\n"
                    f"  moves: move the entry to {IMPLEMENTED} if the artifact now "
                    f"carries a dated row in doctrine/DOCTRINE_STATUS.md; or fix the "
                    f"check, which is permitting where doctrine refuses",
                    file=sys.stderr,
                )
                return 2
            if code != 1:
                failed.append(token)
                print(f"  FAILED       {token:29} {note}")
                for line in out.strip().splitlines():
                    print(f"               | {line}")
                continue
            refusing.append(token)
            print(f"  UNRATIFIED   {token:29} {note}")
            continue
        ran += 1
        if code == 0:
            print(f"  ok           {token:29} {note}")
        else:
            failed.append(token)
            print(f"  FAILED       {token:29} {note}")
            for line in out.strip().splitlines():
                print(f"               | {line}")

    print()
    print(
        f"kernel-gate: {ran} implemented, {len(failed)} failed, "
        f"{len(refusing)} unratified and refusing, {stubbed} stubbed, "
        f"{pending} pending"
    )
    if refusing:
        print(
            "  An unratified check refused, which is the state it is holding rather "
            "than a defect: no run may execute and no case may open until "
            "doctrine/DOCTRINE_STATUS.md carries a dated row for each artifact the "
            "entry names. Run the mode directly to read which rows are missing."
        )
    if stubbed or pending:
        print(
            "  A stubbed or pending check is not a passing check. "
            "See docs/plainsight_handoff.md section 4."
        )
    if failed:
        print(f"  failing: {', '.join(failed)}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
