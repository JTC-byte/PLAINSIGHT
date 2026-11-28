# PLAINSIGHT handoff: current state

Current state only. Rewritten every wave. History lives in
`plainsight_worklog.md` and is never restyled.

Capped at roughly 400 lines, superseded detail moved out rather than accumulated.
ZMeta's handoff reached 2,080 lines carrying eleven superseded state sections,
which is the failure mode this cap prevents.

**Wave:** 0 committed, Step 7 committed in `4e6abda`, Step 8 built in
`0e0c840` and still UNRATIFIED, and the build night of 2026-10-28 committed in
`8583132`: Step 9, Step 12's manifest schema and harness, Step 10 drafted, the
first connector on cassettes, and the application's first slice. Section 1
states which done-whens hold and which are unmet by design.
**Date:** 2026-11-28. This file's commit pins the CI actions by commit (9.38)
on `main` at `5c135cc` (9.37, local); `origin/main` is `352a1ab`, whose
CI run 46067870037 passed every step, as plainsight-12 read it.
**Doctrine:** 58 criteria across four rank-1 files plus advisory HYGIENE.md,
every conclusion stamped, every basis unstamped. Since `4e6abda` two doctrine
passages changed: SS-14 item 3's enforcement state on 2026-11-11, and RT-11's
body in `d586f22`. Patch 4b, the four Class F items with EG-7, no longer
applies to this tree; section 3 says whose decision it is.
**Kernel gate:** 33 entries: 26 implemented and passing, 12 of them self-tests;
4 unratified and refusing as designed; 1 stubbed; 2 pending. `--kernel-gate`
exits 0 on this tree and the pre-commit hook passes. `CONFORMANCE.md` section 4
applies.

**Resume here.** Measure the refs and the tree first, then run
`tools/since_last_record.py` from the last record's stamp over the session's own
transcript and read his lines first. This commit is made on the local branch
`claude/audit-2026-11-26-9fc4f1`, from `5c135cc`, in a worktree, under his
delegation of 2026-11-26 ("Merge and commit locally when green and your doctrine
allows."), and is not pushed; it waits for the final closeout's push at the
parent's call (his line of 2026-11-27), and `.githooks/pre-push` refuses one
that names no written case (`AGENTS.md` section 5). A push, Class F decision,
deploy, tag, mint or secret takes his word. The records are under
`Z-ISR/_session-artifacts/` (section 6): 9.32's and 9.33's in
`2026-11-24-plainsight-lane/`, 9.34's in `2026-11-26-plainsight-lane/phase1/`,
9.35's in its `phase2/`, 9.36's in its `phase1/batch2/`, 9.37's in its `p3/`,
this commit's in its `p938/`, and his 28-item queue, none answered, in
`2026-09-30-plainsight-overnight/MAINTAINER_QUEUE.md`.

---

## 0. The five questions, for the commit that carries this file

**What changed and why.** R3-17's actions half (9.38): `ci.yml` names its two
actions by the commits of v5.1.0 and v6.3.0, which the major tags name today,
and the hygiene gate refuses a `uses:` line pinned any other way.

**Which surfaces moved.** `.github/workflows/ci.yml`,
`tools/validate_hygiene.py`, the hygiene entry's note, 9.38 and the records.

**What validation ran and what passed.** The gate refused the two unpinned
lines and passes on the pins; its self-test fails under twelve mutations; both
commits read from GitHub's API; a second-model read; the kernel gate under
the heavy-run lock and the hook. No CI run has used the pins yet.

**Whether a release baseline changed.** No tag exists; this commit is local.

**What remains open or deferred.** The lane's: C2-07's retention half and
S-49. The maintainer's: R3-16 and R3-17's node half; C1-03's other
form, C2-04's growth half, C4-09 and D3-01; A2 and A9 (9.28); DISCARD_SECONDS
and the four items 9.27 leaves unbuilt; APP-R35 to APP-R38; the Tools tab;
LOCAL_ACTS form A; the 2026-11-24 audit's group (b); the final closeout's
push; act 4 of the demo; the GitHub Support request; the bundle; the
rotation. Sections 3 and 4 hold the rest.

---

## 1. Where the project is

Steps 4 to 9 are committed. Step 8 and Step 10 are drafted UNRATIFIED and refuse
until stamped. Step 12 has its schema, its harness and one connector that
passes DECLARE and rungs 1, 2 and 4 on hand-built cassettes. The application's first slice runs
on the workstation against the synthetic corpus and nothing else.

**Step 8 does not meet its own done-when, and that is the designed posture.**
`tools/validate_authorization.py --fixtures` and
`tools/validate_retention.py --policy --shred-roundtrip` exit 1 because
`doctrine/DOCTRINE_STATUS.md` carries no dated row for any Step 8 artifact.
A criterion absent from the stamp table refuses, a missing artifact refuses, and
a fully stamped state permits, exercised both ways by `--self-test`. Clearing
the exit code is a stamping act and the operator's.

**Step 9 meets its done-when.** Every pointer present in one schema and absent
in the other, or differing in type, enum or required-ness, has a register entry
or sits under `identical:`; every entry carries its rationale, its
`mechanism_preserved` and a `test_ref` that resolves; the forbidden
compatibility string appears nowhere in the tree (one historical line in
`docs/THE-GAMEPLAN.md` is exempted by its hash, reading DR-R2). The register is
drafted by an agent and unreviewed by him, which `CONFORMANCE.md` section 2
states.

**Step 10 does not meet its done-when, by design.** `evaluate()` refuses every
request at step 1 while the SS-14 item 6 artifacts carry no dated row, and
`--dispatch-paths` refuses because `runner/dispatch_allowlist.yaml` does not
exist; its re-measured draft, DA-R2, waits in the record folder for his stamp
(section 3).

**Step 12 is two thirds built.** The manifest schema and validator, the fixture
schema and the rung-4 harness exist and run. The Sherlock connector replays
hand-built cassettes through rungs 1, 2 and 4 (6 of 6 fixtures held, 30 events
graded, none refused, `invoke()` refusing without a permit and reaching no
process or network call) and passes DECLARE since the `platform_from_item`
move of 2026-10-28 (MF-R17, kept by him). The live
canaries, which `docs/PLAINSIGHT-design.md` calls Prove It, are an operator act
never performed; no connector is registered for live use.

**The application's first slice** holds the store, the ingest door, rebuild and
replay, the loopback server, the social web view, the Lineage Drawer, PATHS,
DOSSIER and the SSE stream. **Slice 3 (2026-11-09)** adds the analyst acts
through the door (POST `/acts`), the Merge Sheet, the review strip, undo as a
cancel window, the INSPECTOR's adjudications, and `runner/watchdog.py`; on
LOCAL an act lands nowhere until he sets `LOCAL_ACTS` in `app/config.py`
(reading APP-R31). **The showcase (2026-11-14)** is a second, read-only
front end served with `--ui showcase`; **slice 4** of that day adds the
COLLECTION board on key 5 (section 2). 764 tests with 509 paired
negative controls since amendment 9.37, in the kernel gate, `make test` and
CI and not in the hook or preflight (APP-R30). Its design departures from
`docs/PLAINSIGHT-design.md` are amendments 9.1 to 9.38 at the end of that file,
each dated, each his to decide.

The operator's goal, stated 2026-09-08, is a first full investigation against
consenting subjects who will confirm the findings, who are S1 CONSENTING. The
gate is SS-14 item 6: eight artifacts stamped and a four-check preflight passing
in the runner process. Every one of the eight now exists in some form; only the
two doctrine files are stamped, and `runner/dispatch_allowlist.yaml` exists only
as DA-R2 outside the tree. `synthetic/CAST.md` is present but unsealed. The
operator provisions ISOLATED, the personas, the SIMs, the egress and the consent
records in parallel.

The repository is public at `github.com/JTC-byte/PLAINSIGHT` with the lockdown
applied. Nothing has touched a platform. No account exists. One connector
exists and has never run.

## 2. What exists

| Path | State |
|---|---|
| `LICENSE`, `NOTICE`, `.gitattributes` | Committed in `ac60ac4`; `.gitattributes` gains one line in `8583132` so connector cassettes keep their recorded bytes. |
| `CLAUDE.md` | Committed. Advisory. R6 amended 2026-08-27. |
| `AGENTS.md` | Committed. Section 5 names the gate commands, the twenty-two hook commands, the twenty-three preflight commands, the paths every validator self-test runs on and rule 1's pre-push hook; section 8 sets the handoff standard and the closeout extraction. |
| `CHANGELOG.md` | Committed. One entry per governed commit, newest first. Entries below the 2026-09-07 rewrite entry cite pre-rewrite hashes; that entry translates them. |
| `doctrine/DOCTRINE_STATUS.md` | The pin of record. 58 conclusions stamped, 0 bases. A row of 2026-11-14 records RT-11's amendment. No row for any Step 8 or Step 10 artifact. The R8 row's Item cell carries an escaped pipe that makes the shared reader skip it (section 4). |
| `doctrine/SUBJECT_SELECTION.md`, `doctrine/RETENTION.md` | SS-1 to SS-21 and RT-1 to RT-19. Patches 1, 2 and 3c in. RT-11 amended in `d586f22`: no override lifts the halt. Sentences at SS-14 items 5 and 6 describe mechanisms as unwritten that now exist (section 4). |
| `doctrine/EGRESS.md`, `doctrine/CREDENTIAL_LIFECYCLE.md`, `doctrine/HYGIENE.md` | EG-1 to EG-6, CR-1 to CR-8, HY-1 to HY-4. EG-7 is drafted in patch 4b, not applied. |
| `doctrine/RETENTION_LEDGER.md`, `doctrine/DISCLOSURE.md` | **Both missing.** The ledger is required at v0.1 (RT-10) and Step 11 delivers it. DISCLOSURE.md is owed since RT-18 created a second egress path. |
| `CONFORMANCE.md` | Committed; sections 1 to 4 rewritten in `8583132` to the tree as it is: the register exists and is unreviewed, one connector passes DECLARE and rungs 1, 2 and 4 with the live canaries unperformed, the gate exits 0. |
| `spec/layer-model.yaml` | Committed in `f4e00e1`. Eleven readings await confirmation. |
| `spec/pse-semantics-contract.md` | Committed in `4e6abda`. **UNRATIFIED.** `pse-event-0.1`, Unlocked. Its sections 5 and 12 are SS-14 item 6 stamp targets. Lines 33 to 34, 65 to 66, 695 to 696 and 732 to 736 now describe the register, the store and the connector in a tense the tree has passed; rank 2, his to amend. |
| `spec/divergence-register.yaml`, `spec/divergence-register.md` | **Committed in `8583132`.** 30 entries (REPLACE 16, NEW 7, DROP 5, INVERT 1, KEEP 1), 8 identical pointers, readings DR-R1 to DR-R4 and entry readings on DR-10, DR-22 and DR-23; the Markdown is generated by `tools/render_divergence_register.py` and checked for drift. |
| `schema/pse-event-0.1.schema.json` | Committed in `4e6abda`. **Generated.** |
| `schema/subject-authorization.schema.json` | Committed in `0e0c840`. Hand-authored, UNRATIFIED. Its `read_by` sentence says `evaluate()` validates the record against it, which the draft guard does not (SG-R13). |
| `schema/connector-manifest.schema.json` | **Committed in `8583132`.** Hand-authored, draft 2020-12, every object closed; five kinds, emits at layer observation only, both canaries required with placeholder inputs, `canary_subject_class` from {synthetic, institutional}, a bystanders block with SS-10's three classes and dispositions {count_only, refuse}, lineage with a stratum and no duration, render strings refusing markup, `interaction_class` closed to R7's two values. Readings MF-R1 to MF-R22 in the validator's docstring; `platform_from_item` on an endpoint-unit connector since 2026-10-28. |
| `policy/semantics.yaml`, `policy/lineage.yaml`, `policy/producer-authority.yaml`, `policy/violation-codes.yaml` | Committed in `4e6abda`. **Generated.** 57 codes. |
| `policy/subject-authorization.yaml`, `policy/retention.yaml` | Committed in `0e0c840`. Hand-authored, UNRATIFIED. `policy/retention.yaml` line 868 reads `present: true` for `canary_subject_class` since 2026-10-28, on his instruction (section 3); since `d586f22` its halt compiles `override: none` and its open entries are U-01 to U-16. `policy/subject-authorization.yaml` lines 121 to 123 and 469 call `--dispatch-paths` deferred. |
| `conformance/must-pass.jsonl`, `conformance/must-fail.jsonl` | Committed in `4e6abda`. **Generated.** 44 events, 98 fixtures. No value appears in either. |
| `conformance/gate/`, `conformance/retention/` | Committed in `0e0c840`. The gate corpus uses the pre-Step-12 bystander shape while the guard reads the Step 12 block (VA-U1 open). |
| `conformance/connector-harness/fixture.schema.json`, `README.md` | **Committed in `8583132`.** The fixture shape: `event_count` and `cassette` on an events fixture, `refusal_code` on a refusal, the fixed adapter-state enum, placeholder-only inputs. |
| `ontology/selectors.yaml` | Committed in `f4e00e1`. 19 selectors, 5 proposed and unstamped. Lines 89 to 90 and 96 to 99 describe the guard and `interaction_class` in a tense the tree has passed. |
| `synthetic/CAST.md`, `synthetic/GROUND_TRUTH.yaml` | Committed in `f4e00e1`. DRAFT, UNSEALED, placeholders only. |
| `runner/retention_sweep.py`, `runner/verify_shred.py` | **Committed 2026-11-09, drafted refusing.** The sweep decides every case, refuses every due one, deletes nothing and writes its heartbeat per held case last; verify_shred runs the five checks as PASS, FAIL or NOT RUN, has no passing path for checks 1, 2 and 4, and reports no pass while the fixture is unstamped; check 3 fails on a file SQLite keeps beside the case database; readings RS-R1 to RS-R8 in the docstrings; 18 checks and 52 controls in `app/tests/test_retention_sweep.py`. The four reads' open findings are listed in the worklog entry of 2026-11-09 under What is not claimed, and `app/README.md` names the behaviours with no control. The shred, the ledger and the receipt wait on the ISOLATED store and his stamps. |
| `runner/subject_guard.py`, `runner/tests/` | **Committed in `8583132`, drafted UNRATIFIED.** `evaluate()` returns a Decision that serializes as a COLLECT_EVENT; the live pin refuses at step 1; 23 tests under pytest and as a script, one since 2026-11-26 telling step 3's three halves apart; readings SG-R1 to SG-R18 in the docstring. `runner/dispatch_allowlist.yaml` does not exist. |
| `connectors/sherlock/` | **Committed in `8583132`.** `manifest.yaml`, `adapter.py` (parse, emit, permit-gated invoke), `site_facts.json` (481 sites from `data.json` at 9100f9d), three hand-built cassettes, `fixtures.jsonl`, 53 tests (51 at `8583132`), `README.md` with SH-R1 to SH-R18. Never run. |
| `app/` | **Committed in `8583132`.** 59 files: the store, the ingest door, projections, rebuild and replay, the loopback server, the social web view, the Lineage Drawer, PATHS, DOSSIER, INSPECTOR, SSE, the static front end, `README.md`, and 195 tests with 91 paired controls (now 91 files, and 764 tests with 509 controls, section 1). Readings APP-R1 to APP-R30. In the kernel gate, `make test` and CI. **Since 2026-11-16** the server refuses a write before its body is read unless its Origin, Sec-Fetch-Site, token and Content-Type admit it, discards a refused write's body unparsed so that its refusal reaches the page, binds for exclusive use where the platform offers it, reports a bind the platform refuses as BIND_REFUSED_PORT, and every text field of both front ends carries the five attributes (amendment 9.27). **Since 2026-11-18** the egress guard compares what can carry a case value and not, outside a refusal's detail and the deep dive's body, the server's own words; the cookie is read pair by pair; a sixth attribute, writingsuggestions, is set; a port out of range and a uuid with a newline are refused (amendment 9.28). **Since 2026-11-24** a read or write a page on another site sent is refused before any store is opened, each workspace key takes one shape, act keys wait a second after the window gains focus, and of a route's own headers only three leave the server (amendment 9.32). **Since 2026-11-25** a target the standard library cannot split is refused as no route, 404, and not answered as a fault (amendment 9.33). **Since 2026-11-26** a request line with no version or naming HTTP/0.9 is refused, every request line of words the standard library refuses is answered with the security headers, and `--port 80` is refused before a socket (amendment 9.34); six more controls pin the guard's compared half. **Since 2026-11-27** a body nested past the parser's depth and a text field holding a lone surrogate are refused, not answered as a fault, the web's SVG draws a character XML forbids as U+FFFD, and the ingest parses the bytes the door checked (amendment 9.35); the acts route refuses a closed field outside the schema's tokens before the target or any row of the case is read (amendment 9.36). |
| `app/showcase/`, `app/http/overlay.py` | **New on 2026-11-14.** A second static front end (22 files, GET only, no browser storage) served with `--ui showcase`; the classic one stays the default. `--overlay` serves a display file whose reader admits fictional stand-ins only and refuses a file inside the store or any git working tree, and a case pack in it answers the page's requests in the page. 30 checks and 98 controls in `app/tests/test_showcase.py` since 2026-11-27, those that run JavaScript under node, which the kernel gate requires. **Since 2026-11-27** the overlay opens one regular file once and reads no more than its cap, and refuses a deep file, a real number beside a fictional one and, in an overlay value, a bare clock time (amendment 9.35). Amendment 9.24, which he ruled stands; the idiom's direction is his separate decision. |
| `app/model/collection.py`, `app/static/views/collection.js` | **New on 2026-11-14 (slice 4).** GET `/api/cases/{case}/collection` and key 5 in the classic front end: a board for one case with a row per connector manifest, each UNVERIFIED on the server's flag because LOCAL executes no connector (EG-1), the case's CONNECTOR_HEALTH events as dated records, and a record for a connector the checkout does not carry listed apart. `halt_line` in `app/model/reads.py` names the failed shred's case, time and check and says this build reads no clearing. 20 checks and 55 controls in `app/tests/test_collection.py`. Readings APP-R35 to APP-R38; amendments 9.25 and 9.26. The showcase does not read the route. |
| `tools/validate_hygiene.py` | **Since 2026-11-26** refuses a key written twice in one mapping of any tracked YAML file (HYGIENE_YAML_KEY_REPEATED), and its voice and citation checks reach `app/README.md`, `connectors/sherlock/README.md` and three READMEs under `conformance/`. Its self-test plants both and fails under the old globs. **Since 2026-11-27** its governed set reaches `synthetic/CAST.md` and its self-test refuses a tracked Markdown file no glob reaches; its inventory reads no tool named only in a Makefile comment; a file that is not UTF-8 is refused as HYGIENE_TREE_UNREADABLE, exit 2; a citation into a sibling repository is read where it leads from the main checkout, and one whose repository stands without its path is refused as HYGIENE_SIBLING_CITATION_BROKEN (9.36). **Since 2026-11-28** it reads each action a workflow under `.github/` names through the YAML parse and refuses one not pinned to a commit with its release beside it, as HYGIENE_ACTION_UNPINNED or HYGIENE_ACTION_UNREAD (9.38). |
| `tools/generate_pse.py`, `tools/build_corpus.py`, `tools/validate.py`, `tools/validate_layer_model.py`, `tools/validate_doctrine.py`, `tools/validate_ontology.py`, `tools/validate_cast.py`, `tools/since_last_record.py`, `gate_log.py` | Committed earlier, unchanged in `8583132`. Since 2026-11-27 `tools/validate_doctrine.py` reconciles each criterion's marker with the Ratified table both ways (9.36). |
| `tools/validate_authorization.py` | **Extended in `8583132`**, 5,768 lines now: `--dispatch-paths` implemented with 61 planted self-test cases; VA-R5 recorded; VA-R6 applied as the session's reading (section 3); VA-U2 and VA-U3 stay open. |
| `tools/validate_retention.py` | **Touched in `8583132`:** `MANIFEST_VALIDATOR_REQUIRES_CANARY` is now true, the RT-15 comment says the part measures present, and the self-test's mutation flips the flag. **In `d586f22`** its halt pin holds no override and closes the halt block and the ledger's recorded acts to what the pin names. Its self-test holds 205 breaks and passes, and since 2026-11-27 runs the repository scan in both modes over a scratch repository holding a staged filled selector. |
| `tools/pin_of_record.py` | **Extended in `8583132`** with PIN-R9 (`Pin.decisions`, `decision_stamped`); 35 self-test cases. |
| `tools/validate_manifest.py`, `tools/validate_divergence_register.py`, `tools/render_divergence_register.py`, `tools/validate_connector_conformance.py` | **New in `8583132`.** Item 8 (2026-11-10) added the manifest tool's must-fail walk and its adapter check, a shape check that prints what it cannot read as NOT READ. Self-tests of 374 cases (77 breaks, 11 permits, 286 controls), 41 breaks, a drift check, and 26 plants. **Since 2026-11-27** the divergence self-test calls `main()` over a hand-edited rendering, its compat-claim scan reads each tracked file's staged copy where it differs from the working copy and holds an exemption only where every copy carries its line, and the connector-conformance self-test calls `run()` over a clean copy and a plant. |
| `tools/validate_conformance.py` | **Extended in `8583132`.** `KERNEL_GATE` carries thirty-three entries, `app-tests` among them and `push-rule-self-test` since 2026-11-12. Since 2026-11-27 app-tests runs with PLAINSIGHT_REQUIRE_NODE=1 (`ENTRY_ENV`). |
| `Makefile`, `ci.yml`, `.githooks/pre-commit` | **All three touched in `8583132`.** `make preflight` runs twenty-three commands and the hook twenty-two, the twelve self-tests among them. CI runs eleven self-tests as named steps before the kernel gate, clones the public `zmeta-spec` at v1.1.27 for the register's diff, installs pytest, runs the guard tests in its Mechanism tests step and the adapter and application tests as named steps. Since 2026-11-10 its last step refuses a history that holds an author or committer address other than a GitHub no-reply address. |
| `tools/push_rule.py`, `.githooks/pre-push` | **New on 2026-11-12.** Rule 1 of `AGENTS.md` section 5 as a mechanism: the hook refuses a push unless `PLAINSIGHT_PUSH_CASE` names a written case naming the new tip of every ref it updates and every ref it deletes; `git push --no-verify`, a checkout whose `core.hooksPath` is unset and a worktree at an older commit skip it, unless the worktree's own `config.worktree` sets `core.hooksPath`, as the desktop app's worktrees set it to the main checkout's absolute `.githooks`. A self-test of 25 checks, 8 through the real hook into a scratch repository; sixteen mutants seen failing. |

## 3. What blocks

Everything in this section is the operator's, and none of it is an agent act.

**DA-R2, the dispatch allowlist.** Class F by `AGENTS.md` section 3. The
re-measured draft is in the record folder beside DA-R1 and its argument, never
in the tree. It covers the four sites `--dispatch-paths` finds outside the gate:
two `subprocess.run` calls in the ingest door (git and the generator check), the
loopback listener's class statement, and the operator-gated docker test. A
stamp is a whole-artifact dated row he authors, and any change to the list
after it is a new Class F act.

**The 29 decisions in the register** of Step 8, the readings of
Steps 9, 10 and 12 and the application (DR, MF, now to MF-R22, PIN-R9, SG, VA,
DA, SH, CC, APP, now to APP-R38, and RS-R1 to RS-R8), and the design
amendments 9.1 to 9.38. Each is recorded where its artifact is and in the
record folder. Four of MF's, put to him by name, he kept on 2026-11-11.

**Patch 4b.** Four Class F items: EG-7, CR-3's environment-variable item, CR-6's
clearing act, EG-2's vault-key custody sentence. It no longer applies cleanly:
`git apply --3way` applies two files and `DOCTRINE_STATUS.md` with one table
conflict.

**What blocks the first live run is SS-14 item 6**, a list rather than a step:
the two doctrine files per criterion; `policy/subject-authorization.yaml` and
its schema; `policy/retention.yaml`; `ontology/selectors.yaml` with its five
proposed rows; the contract's sections 5 and 12; `synthetic/CAST.md` sealed and
hash-pinned; `runner/dispatch_allowlist.yaml`; and the four-check preflight in
the runner process. Only the two doctrine files are stamped. The commit that
completes item 6 also edits row 8 of `conformance/gate/decisions.jsonl` and
moves the entries that then permit out of UNRATIFIED. The cast is filled and
sealed in one commit, and an agent filling it would fabricate the ground truth
the seal exists to fix. EG-2 and RT-4 have no later date: the ISOLATED
environment exists before the first blob, and the application's SQLite engine
refuses ISOLATED outright until the Postgres engine exists.

**The operator's parallel track**, from the provisioning plan and the 2026-09-09
checklist: a DigitalOcean account separate from the estate, a mailbox at an
outside provider first, physical prepaid SIMs one per persona, mobile egress per
session-bearing persona, the consent records, and a paid search API only if
org-to-person bootstrapping is wanted (EG-7). Five personas is about 1,720
dollars non-recurring and 205 a month.

## 4. Known gaps

- **Two sentences in rank-1 doctrine and six in rank-3 files describe
  mechanisms as unwritten that now exist:** `doctrine/SUBJECT_SELECTION.md`
  lines 792 to 793 and 823 to 828 (SS-14 items 5 and 6), the two policy
  passages, the schema's `read_by` sentence, two ontology passages named in
  section 2 and `ontology/selectors.yaml` line 825. Each file is his to amend.
- **The R8 row of `doctrine/DOCTRINE_STATUS.md` carries an escaped pipe** in its
  Item cell, so the shared reader splits it into seven cells and skips it, and
  SS-10 never reaches the pin. A one-character doctrine edit, drafted in the
  Phase B record; or a reader change with a PIN reading.
- **No bystander class exists for people inside an area**, so no geo connector
  can pass manifest validation until one is ratified (MF-R2, Class F).
- **`--dispatch-paths` is syntactic and intra-procedural.** It cannot see a call
  through an unresolvable object, a module loaded by path and executed, or code
  generated at run time; the credential-draw patterns name an API the pool does
  not have. VA-U2 and VA-U3 remain open.
- **The RT-15 repo scan does not see a bare username in a CSV** (no selector
  type beside it); the harness placeholder rule is the check that does.
  Hygiene's governed set reaches the Markdown beside the code since
  2026-11-26 and `synthetic/CAST.md` since 2026-11-27.
- **The sibling citation check reads only `../` citations on disk** (9.36).
  One that leaves the disk before a repository is found, every sibling but
  zmeta-spec in CI, is counted unchecked; one written without `../` is not
  read, as at `doctrine/SUBJECT_SELECTION.md` lines 258 and 300, both rank-1.
- **A limit of the retention gate, found on 2026-11-16.** RT-11's halt check
  holds the freeze and disclosure export acts by name only and reads no
  override written outside the halt block and the ledger's list, as RT-11's
  own body states. A YAML key written twice is refused by the hygiene gate
  since 2026-11-26.
- **Two defects found on 2026-09-11 and not fixed:** `evidence_ref` in the
  authorization schema admits no value (`"not": {}`), and SA-U16's
  `decided_at_step` placement is not wire-legal. Changing either is Class F.
- **Three of RT-15's four enforcement parts are in place.** The one absent is
  the code `FIXTURE_CONTAINS_LIVE_SELECTOR` in the wire vocabulary; git history
  is out of reach of any commit-time check.
- **Seven generation readings (S7-R1 to S7-R7) and eleven layer-model readings
  (LM-R1 to LM-R11) await confirmation.** Reversing LM-R2 is five edits in a stated
  order.
- **Five codes have no fixture, by design**, and the `temporal_never_repaired`
  fixture does not exist. `ABSENCE_CLAIMED_WITHOUT_CANARY` fires on every
  `attempted_and_absent`, which is why the Sherlock adapter emits no claim for a
  non-claimed row.
- **`tools/validate_ontology.py --matchers` is STUB and scores nothing**; its
  structural half and `--corpus` (IMPLEMENTED) run since 2026-11-02.
- **The application** is checked by static string tests and the served JSON and
  SVG after the fixer, not by a browser pass; the corpus web lays out at about
  2048 by 1143 pixels with edge labels overlapping near the centre; the Postgres
  DDL has never been applied to a server (parity is names only); the
  `rollup_vocab` guard on SQLite is a connection-scoped trigger; the pin reads
  EG-2 and RT-4 as stamped through whole-artifact rows, so only ISOLATED and an
  Encryptor stand between a caller and a blob write on the Postgres engine
  (APP-R13).
- **No browser has run the HTTP boundary** (9.27, 9.28, 9.32, 9.34); CI ran 9.28
  on `4740ec8`; its discard misses an unfinished request head, which only 9.27's
  request timeout reaches, and that needs his number; P6's A2 and A9 are open,
  and the Phase 1 scope in `2026-11-26-plainsight-lane/phase1/` marks the rest.
- **The store writes only into a held case** since amendment 9.21: every
  entry point that writes refuses a case the registry does not hold open
  (CASE_CLOSED_TO_WRITES) and a second spelling of an open case's id
  (CASE_ID_SPELLING_DIFFERS). A case database with no registry row is still
  written into by a first batch. `app rebuild --verify` copies held cases
  only (9.23) and exits 1 on an open row whose database is gone (9.26). The
  maintainer decides whether the guard stands on every write path.
- **The voice pass is parked.** Not on the path to a first run.
- **The cast is unsealed**, so nothing is scoreable and SS-14 item 6 refuses all
  collection.
- **Every basis stamp is unstamped**, the oldest open item.

## 5. The reviews

Step 7's generated artifacts are checked three ways (the two `--check` modes and
`tools/validate.py` with its self-test); a second pass read the generator
against the model on 2026-10-02 and returned twenty findings, all open and all
class B or A, queued as plainsight-26 where they touch the contract. Step 8 was
reviewed adversarially on 2026-10-01 and in six later passes; the records are
`REVIEW.md`, `REVIEW2.md` and `STEP7_REVIEW.md` in the overnight folder.
Every implemented gate entry of that time was seen failing under a negative
control on 2026-10-18 (the audit folder).

**The build night of 2026-10-28** reviewed each phase the same way (lenses,
three refuters per finding, a fixer with a control per fix, a verifier); the
counts per phase are in its record folder. The six new gate entries and the
three that changed state have not been through a negative-control audit of the
2026-10-18 kind; their self-test controls were seen failing in each run. Item
5's slice 3 was read by one Opus 5.5 second model and item 7's draft by four in
turn (the 2026-11-09 folder); each read of item 7 found defects or gaps, which
were fixed before the commit or are recorded as open. A Sonnet second model
read the showcase on 2026-11-13, a Fable 5.2 one its overlay work on 11-14,
and an Opus 5.5 one slice 4's first build that day; what each found is fixed.
Opus 5.5 models read the RT-11 paper and change on 11-14 and its rework on 11-16;
Opus models read the HTTP boundary's build, Fable 5.2 its rework twice, 9.28, 9.32 to 9.38, and the UI changes 9.29 to 9.31; the Phase 2 audit's five code lenses were read by Sonnet 5.5 and refuted by Opus 5.5.

## 6. Session context that lives outside this repository

| What | Where | Why it matters |
|---|---|---|
| The build night of 2026-10-28 | `Z-ISR/_session-artifacts/2026-10-28-plainsight-build/` | `README.md` (his release verbatim), one record per phase, the application's design brief, DA-R1 with its argument, the since-last-record extraction, and every lens finding, refuter verdict, fixer and verifier report. |
| The Step 8 decision register | `Z-ISR/_session-artifacts/2026-09-11-plainsight-step8/DECISION_REGISTER.md` | The 51 distinct decisions, 29 of them the operator's. |
| Both doctrine review records and the patches | `Z-ISR/_session-artifacts/2026-08-26-plainsight-doctrine-review/` and `.../2026-09-03-plainsight-doctrine-review-2/` | Patch 4b lives here and no longer applies cleanly. |
| The 2026-09-04 verification records | `Z-ISR/_session-artifacts/2026-09-04-plainsight-record-repair/` | The method every later review copies. |
| The 2026-09-07 history rewrite records | `Z-ISR/_session-artifacts/2026-09-07-plainsight-history-rewrite/` | The pre-rewrite bundle, the only copy of the old history. Unshared. |
| The 2026-11-10 rewrite of `main`, and item 8's reads | `Z-ISR/_session-artifacts/2026-11-09-plainsight-items/` | `README.md`, the plan with the Support request text, the push log and the CI reads, the bundle of the five old commits (unshared, kept until Support acts), and the five second-model reports on item 8 with their dispositions, its patches and its mutant runs. |
| His rulings of 2026-11-11, and the demo | `Z-ISR/_session-artifacts/2026-11-11-plainsight-lane/` | `README.md` with each question, his click and its stamp, and the item 2 patch as he accepted it; the static demo page of invented data and the plan that put it behind a Cloudflare Access sign-in in the estate account (route A, acts 1 to 3 done on his clicks of 2026-11-12, act 4 held for his review). |
| His rulings of 2026-11-12, and the gate of `09caa88` | `Z-ISR/_session-artifacts/2026-11-12-plainsight-lane/` | `README.md` with each question, his click and its stamp, the push rule's mutant log, and that commit's gate and hook logs. The lane's ranked prompts for his team-account instance are in the parent's notes folder of that day. |
| His answers of 2026-11-14 | `Z-ISR/_session-artifacts/2026-11-14-plainsight-lane/` | `README.md`, the record: the landings of `09caa88`, `1aedf36` and `59cb0cf` with their gate and hook logs, slice 4's review and mutant runs, the RT-11 reading paper with the maintainer's decision of that day and the change built on it, and the reports on the HTTP boundary change. |
| `4740ec8` and the other commits of 2026-11-18, and `34c442b`, `1393687` and `d586f22` before them | `Z-ISR/_session-artifacts/2026-11-18-plainsight-lane/`, `2026-11-16-plainsight-lane/` and `2026-11-17-plainsight-lane/` | 2026-11-18: this commit's patch, its Fable read, gate and hook logs; P6 is in `2026-11-12-plainsight-team/`. The first: the RT-11 change placed on `59cb0cf`, the two reads of its rework and `d586f22`'s gate and hook logs; the HTTP boundary rework's brief, its builder's two reports, patches and logs (`http_rework_by_plainsight-7-http/`), and the second read of it as placed on `d586f22`. The second: the confirming read of the should-fix pass, `1393687`'s records kit, gate and hook logs, and this commit's two reads, patches and logs. |
| 9.32 to 9.38 | `Z-ISR/_session-artifacts/2026-11-24-plainsight-lane/` and `2026-11-26-plainsight-lane/` | 9.32's and 9.33's patches, reads, gate and hook logs; `phase1/`, the Phase 1 scope, progress, read and logs of 9.34; `phase2/`, 9.35's lens briefs, reports and verdicts, its second read and its gate and hook logs; `phase1/batch2/`, 9.36's second read and its gate and hook logs; `p3/`, 9.37's seed run of `CRASHES`, reads, gate and hook logs; `c3/`, the C3 mutation run; `p938/`, this commit's read, gate and hook logs. |
| The provisioning plan | `Z-ISR/_session-artifacts/2026-09-08-plainsight-provisioning-plan/PROVISIONING_PLAN.md` | Track B and the critical path to a first S1 run. |
| The overnight records | `Z-ISR/_session-artifacts/2026-09-30-plainsight-overnight/` | The Step 8 and Step 7 reviews, `MAINTAINER_QUEUE.md` with the 28 items, `REPORTS.md`. |
| The cross-session records | The harvest folders of 2026-09-14 through 2026-10-22 and the negative-control audit of 2026-10-18 under `Z-ISR/_session-artifacts/` | The corrected crossings classing, the harvests behind `bf6d5d4` and `37dbcee`, the closeout records of 2026-10-20 and 2026-10-27, and the audit under which all sixteen implemented entries of that time were seen failing. |
| The 2026-09-09 harvest and operator checklist | `Z-ISR/_session-artifacts/2026-09-09-plainsight-harvest-and-operator-checklist/` | The verified shopping list and the identity sequence. |
| DMZ compartment design | `Z-ISR/_session-artifacts/2026-09-02-dmz-design/` | The invariants the ISOLATED environment inherits. |
| Measured Sherlock review, clone and image | `Z-ISR/Sherlock/sherlock/CAPABILITIES.md`, `Z-ISR/Sherlock/sherlock/`, `sherlock-local:0.16.1` | The measured facts the connector's manifest and `site_facts.json` cite, at commit 9100f9d. |

**Worth re-running rather than trusting.** Tool liveness in
`docs/OSINT-COP-tool-review.md` reflects 2026-08-26 and re-probing is an operator
act. The parked voice pass is in `.../2026-09-05-plainsight-voice-pass/`.

## 7. Standing rules a new session should not have to rediscover

- No agent executes a connector against a live platform. `AGENTS.md` section 4.
  `connectors/sherlock/adapter.py` `invoke()` is the one live path, and it runs
  only on a permitted decision from `runner.subject_guard.evaluate()`, which the
  live pin never returns.
- No agent lands a Class F change: patch 4b, DA-R2 and LOCAL_ACTS form A wait.
- No selector belonging to a natural person enters a tracked file; the corpora
  and the cassettes carry bracketed placeholders only.
- **Never edit a generated file by hand.** The schema, the four generated policy
  files and the two corpora are written by `tools/generate_pse.py` and
  `tools/build_corpus.py` alone; `spec/divergence-register.md` is written by
  `tools/render_divergence_register.py` alone.
- Unratified binds nothing, and mechanisms read `DOCTRINE_STATUS.md` through
  `tools/pin_of_record.py` rather than the document they enforce.
- **An UNRATIFIED gate entry asserts a refusal.** Exit 1 is the state the entry
  describes, exit 2 is a tool failure, and exit 0 means the gate list is wrong.
- Repo prose follows Register 1 in `CLAUDE.md` section 4; the contract is
  governed prose and the hygiene gate checks it; a state renders as its
  consequence, never its token, in every refusal string and every view.
- His order of work: 2026-09-08, Step 8 onward toward a first run; 2026-10-16,
  PLAINSIGHT fourth after the TMN, the deploy script and the COP redesign;
  2026-10-28, build everything that needs nothing from him while he provides
  the VMs, domains and SIMs; 2026-11-10, the work parked on 2026-11-09 open.
- A check is green only when its negative control has been seen to fail, his
  rule of 2026-10-16; a report names the control, or marks the check unproven.
- A parent's relay binds only under a delegation line he typed naming that
  parent; his words typed in the PLAINSIGHT chat outrank a relay that differs.
- His machine-load rule of 2026-09-30: one workstation, one test run at a time,
  three agents across the estate at most.
- **The public repository is `origin`, and work reaches `main` by one route:**
  push the branch, open the pull request, read every step of its CI at that
  head, then fast-forward `main` to that head by a push, each on his word.
  Never GitHub's rebase or squash merge, which rewrites the commit with the
  merging account's email as committer (section 0). Read the committer after
  any landing. Commits carry the no-reply address and no agent trailer.
- **Two rewrites changed hashes.** Worklog entries older than the 2026-09-07
  rewrite entry, all in the archive, and changelog entries below that entry
  cite pre-rewrite hashes, which it translates. Since 2026-11-10, `8507464`,
  `6bb3c16`, `c54ea6c`, `48897c7` and `9f39b1a`, two of which the worklog of
  2026-11-09 cites, are `66f1431`, `8933b95`, `37f1431`, `599e9d3`, `69dd29b`.
- The gates need PyYAML and jsonschema; the guard, adapter and application
  tests need pytest (`AGENTS.md` section 5).
- **The worklog is capped at ten live entries and the hygiene gate refuses an
  eleventh.** Each closeout moves the oldest live entry into
  `plainsight_worklog_archive.md` unedited before adding its own.
- Write the handoff in the tense of the tree the commit will create, per
  `AGENTS.md` section 8; stage first and reconcile against the staged list.
- Only CI on Linux checks a file mode. The Edit tool on Windows writes CRLF into
  an existing file; `.gitattributes` normalizes the index, and tracked files
  are edited as bytes by script so that the working copy stays LF.
- Harness facts: a Bash heredoc breaks on an apostrophe, and the command after a
  failed heredoc still runs; a worktree runs its own tree's `.githooks` unless
  its `config.worktree` names another (section 2); an agent's task output file
  is often empty, so its report comes from the completion notice or the
  workflow's `journal.jsonl`.
