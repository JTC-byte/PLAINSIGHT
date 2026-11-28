# Changelog

Advisory, Class A. One entry per commit that changed a governed artifact, newest
first, in the shape `ZMeta/zmeta-spec/CHANGELOG.md` uses: what changed, which
surfaces moved, what validation ran, and what did **not** change. The last of
those is the half a reader needs most, because an entry that only lists additions
leaves them guessing about the rest.

**Backfilled 2026-09-04.** `docs/THE-GAMEPLAN.md` section 2.1 registers this file
at v0.1 and it did not exist until the fourth commit, so the first three entries
were written after their commits rather than at the time. Each says so.

**From the next change onward an entry rides in the same commit as the work it
describes, and cites no hash**, because it cannot know its own. That is the
convention `ZMeta/zmeta-spec/CHANGELOG.md` follows, where a hash appears only
when an entry refers to some other commit. It also terminates a regress the first
four entries walked into: an entry added after the fact needs a commit, which
needs an entry, which needs a commit.

## [Unreleased]

Nothing is released. PSE has no version, no tag, and no published artifact, and
`CONFORMANCE.md` states the bar that would have to be met first.

- **2026-11-28. The two CI actions are pinned by commit, and the hygiene gate refuses a `uses:` line pinned any other way (amendment 9.38).**

  **What changed.** `.github/workflows/ci.yml` names `actions/checkout` and
  `actions/setup-python` by the commits their releases v5.1.0 and v6.3.0
  name, which are also the commits the major tags name today, with the
  release written after each. `tools/validate_hygiene.py` reads each action a
  workflow under `.github/` names through the YAML parse, and refuses one
  named by a tag, a branch, a short commit or a commit with no release beside
  it as HYGIENE_ACTION_UNPINNED at its line, and one written in a form whose
  release cannot be read as HYGIENE_ACTION_UNREAD (R3-17's actions half).

  **Which surfaces moved.** `.github/workflows/ci.yml`,
  `tools/validate_hygiene.py`, `tools/validate_conformance.py` (the hygiene
  entry's description), `docs/PLAINSIGHT-design.md` (9.38), the handoff, the
  worklog and its archive, and this file.

  **Validation.** The gate refused the two unpinned lines and passes on the
  pinned file. Its two new self-test rows, between them, fail under each of
  twelve mutations of the scan, among them its call removed from `check()`,
  the commit's end anchor dropped and the unread refusal dropped. Each commit
  read from GitHub's API as both its release
  tag's and its major tag's. A second model read the diff. The kernel gate
  and the hook ran on the staged tree under the heavy-run lock. No CI run has
  used the pins; the closeout's push is the first.

  **What did not change.** No application code, test, control, doctrine,
  schema, policy or generated file. No KERNEL_GATE entry, Makefile target or
  hook command is added. R3-16's pip pins and R3-17's node and runner image
  stay open.

- **2026-11-28. The audit's banked lane items and C3's survivor: a crash satisfies a control only where a table names it, each module's control count is exact, a crash behind an unratified entry exits 2, two validators refuse a dropped mode, three `--check` modes compare bytes, the overlay's handle test gains a check, eighteen unread names go (amendment 9.37).**

  **What changed.** `app/tests/test_controls.py` lets a check that fails only
  because `helpers.refusal_of` met a crash satisfy its control only where
  `CRASHES` names that control and the exception, five rows, and `COUNTS`
  holds each module's exact number of controls; two breakers whose crash
  stood in for their rule now remove the rule. `tools/validate_authorization.py`
  and `tools/validate_retention.py` refuse an uncaught exception with exit 2,
  so the kernel gate reads a crash behind an UNRATIFIED entry as FAILED.
  `tools/validate.py` refuses `--kernel` or `--self-test` beside another mode,
  and `tools/validate_cast.py` `--self-test` beside `--placeholder-scan`.
  `tools/generate_pse.py --check`, `tools/build_corpus.py --check` and the
  divergence register's rendering read compare bytes, so a CRLF rewrite is
  stale, at the ingest door too. The Sherlock README states which bytes
  `source_sha256` hashes and that no tool recomputes it. The overlay's handle
  test, which the C3 mutation run left unchecked, has a check. Eighteen names
  no code reads are removed.

  **Which surfaces moved.** `app/tests/test_controls.py`,
  `app/tests/helpers.py`, `app/tests/test_corpus.py`,
  `app/tests/test_showcase.py`, `app/tests/test_door.py`,
  `app/tests/test_retention_sweep.py`, `app/http/acts.py`,
  `app/model/reads.py`, `app/store/db.py`, `app/store/envelope.py`,
  `app/store/ingest.py`, `app/showcase/app.css`,
  `connectors/sherlock/adapter.py`, `connectors/sherlock/README.md`,
  `runner/retention_sweep.py`, `tools/validate.py`, `tools/validate_cast.py`,
  `tools/validate_authorization.py`, `tools/validate_retention.py`,
  `tools/generate_pse.py`, `tools/build_corpus.py`,
  `tools/validate_divergence_register.py`, `tools/validate_manifest.py`,
  `tools/validate_connector_conformance.py`, `tools/validate_conformance.py`,
  `app/README.md`, `docs/PLAINSIGHT-design.md` (9.37), the handoff, the
  worklog and its archive, and this file.

  **Validation.** 509 paired controls, two more, each seen turning its check
  red; each of the three byte fixes reverted alone seen failing its check; the
  handle check seen failing under the mutant C3 left alive; the harness's
  halves of C1-02 each mutated and seen failing its test; a control deleted or
  added seen failing `COUNTS`; each new self-test row seen failing with its
  refusal removed, and the two crash rows with `__main__` calling `main`.
  CRASHES was read from one whole run of the controls under the heavy-run
  lock and each row by a second model. The C3 mutation run caught 43 of 44
  mutants on `352a1ab`. The kernel gate and the hook ran on the staged tree
  under the lock.

  **What did not change.** No doctrine, schema, ontology, policy, generated
  file or stored row. No KERNEL_GATE entry, Makefile target or hook command is
  added. The application refuses one thing more, a CRLF rewrite of a
  generated file at the ingest door, and is otherwise unchanged; every
  validator refuses what it refused before and refuses more.

- **2026-11-27. Phase 1's second batch: the acts route closes four fields to the schema's tokens (amendment 9.36); the hygiene gate reads a citation into a sibling repository where it leads; the doctrine gate reconciles each marker with the Ratified table; the port-80 control closes its server.**

  **What changed.** A value of in_course_of, entity_type, anchor_selector_type
  or band outside the tokens `schema/pse-event-0.1.schema.json` states for it
  is refused at the acts route as BODY_REFUSED, before the target or any row
  of the case is read, where the route took 1 to 2,000 characters and the
  model refused the value after the target was read. The tokens are read from
  the schema. The hygiene gate reads each backticked `../` citation in the
  governed files outside the voice-exempt ones from the main checkout, found
  through git's common directory, and refuses one whose sibling repository
  stands there without the cited path as HYGIENE_SIBLING_CITATION_BROKEN; a
  citation that leaves the disk before a repository is found is counted
  unchecked, and a name or path in `RETIRED_SIBLINGS` is checked where it
  stands now. A citation written without `../` is not read. The doctrine
  gate refuses a marker recording a conclusion the Ratified table does not
  stamp as DOCTRINE_MARKER_AHEAD_OF_PIN, and an UNRATIFIED marker on a
  criterion the table stamps as DOCTRINE_STAMP_DISAGREEMENT. The port-80
  control of 9.34 closes the server it binds.

  **Which surfaces moved.** `app/http/acts.py`, `app/tests/test_acts.py`,
  `app/tests/test_http.py`, `app/tests/helpers.py`,
  `tools/validate_hygiene.py`, `tools/validate_doctrine.py`,
  `tools/validate_conformance.py`, `app/README.md`,
  `docs/PLAINSIGHT-design.md` (9.36), the handoff, the worklog and its
  archive, and this file.

  **Validation.** 507 paired controls, two more, each seen turning its check
  red; the hygiene self-test's new rows and the doctrine self-test's plants
  each seen failing under their removals; the port-80 control's old form seen
  failing under `-W error::ResourceWarning -W
  error::pytest.PytestUnraisableExceptionWarning`. A second model read the
  diff before the commit, and its fixes were each seen failing under a
  mutant. The kernel gate and the hook ran on the staged tree under the
  heavy-run lock.

  **What did not change.** No doctrine, schema, ontology, policy, generated
  file or stored row. No KERNEL_GATE entry, Makefile target or hook command is
  added. Every act the route admitted with a legal token it still admits, and
  every validator refuses what it refused before; the hygiene and doctrine
  gates refuse more.

- **2026-11-27. Phase 2's audit fixes: seven security findings closed in the application (amendment 9.35); checks and self-tests run the mechanism they name; the compat-claim scan reads the index; four validators refuse an unreadable input with exit 2; the kernel gate requires node for the application tests.**

  **What changed.** The web's SVG draws a character XML 1.0 forbids as U+FFFD;
  a write's body or a corpus line nested past the JSON parser's depth is
  refused as not JSON, where the server answered SERVER_FAULT on Python 3.12
  and 3.13 on Windows; an act's text field holding a lone surrogate is refused
  with BODY_REFUSED; `app ingest` parses the bytes the door checked, bound on
  LOCAL to HEAD's blob; the display overlay opens one regular file once, reads
  no more than its cap, refuses a file nested past the parser's depth and a
  real number beside a fictional one, and bounds an email's local part. The
  first-load guard check runs `boot.js` under node; the boundary,
  payload-delete and constructor scans read what they missed; the discard
  check waits for the server rather than a sleep. The retention,
  connector-conformance and divergence self-tests drive their gate's own entry
  over a planted break. The divergence gate's compat-claim scan reads each
  tracked file's staged copy where it differs from the working copy, and an
  exemption holds only where every copy of its file carries its line. The
  doctrine, cast, validate and hygiene gates exit 2 with a REFUSED line on an
  input that is not UTF-8, not JSON, or nested past the parser's depth. The
  hygiene inventory ignores a Makefile comment, and its governed set reaches
  `synthetic/CAST.md`. The kernel gate runs app-tests with
  PLAINSIGHT_REQUIRE_NODE=1.

  **Which surfaces moved.** `app/model/svg.py`, `app/http/acts.py`,
  `app/http/server.py`, `app/http/overlay.py`, `app/store/door.py`,
  `app/store/ingest.py`, six test files under `app/tests/`,
  `tools/validate_retention.py`, `tools/validate_connector_conformance.py`,
  `tools/validate_divergence_register.py`, `tools/validate_doctrine.py`,
  `tools/validate_cast.py`, `tools/validate.py`, `tools/validate_hygiene.py`,
  `tools/validate_conformance.py`, `app/README.md`, `AGENTS.md` section 5,
  `README.md`, the comments of `.githooks/pre-push` and
  `.github/workflows/ci.yml`, the docstrings of `runner/retention_sweep.py` and
  `runner/watchdog.py`, amendment 9.28's guard sentence,
  `docs/PLAINSIGHT-design.md` (9.35), the handoff, the worklog and its
  archive, this file.

  **Validation.** 505 paired controls, twenty-three more, each seen turning
  its check red; each application fix reverted in place turns its check red;
  each validator's new self-test row turns red under its mutation and the
  self-test passes on this tree. A second model read the whole diff before the
  commit, and its two must-fixes and seven should-fixes are taken, each
  control seen failing. The kernel gate and the hook ran on the staged tree
  under the heavy-run lock.

  **What did not change.** No doctrine, schema, ontology, policy, generated
  file or stored row. No KERNEL_GATE entry, Makefile target or hook command is
  added. Every validator refuses what it refused before; the divergence and
  hygiene gates refuse more, and four validators now exit 2 where they exited
  1 on an unreadable input.

- **2026-11-26. Phase 1's first batch: a request line with no version is refused with the security headers, and port 80 before a socket (amendment 9.34); a YAML key written twice is refused; six controls pin the guard's compared half.**

  **What changed.** A request line of two words, or one whose last word is
  HTTP/0.9, is refused as REQUEST_MALFORMED, 400, and every request line of
  words the standard library refuses is answered over HTTP/1.0 with a status
  line and the security headers, where each was a bare body. `--port 80` is
  refused with the new BIND_REFUSED_DEFAULT_PORT before any socket exists. The hygiene gate
  refuses a key written twice in one mapping of any tracked YAML file
  (HYGIENE_YAML_KEY_REPEATED), refuses a file it loads and cannot read
  (HYGIENE_YAML_KEY_UNCHECKED), and reaches five READMEs beside the code. New
  tests pin the egress guard's compared half and each half of the subject
  guard's step-3 class clause. Three test texts cite the repository in place
  of the design brief, and `refusal_body`'s docstring is corrected.

  **Which surfaces moved.** `app/http/server.py`, `app/refusals.py`,
  `app/tests/test_http.py`, `app/tests/test_corpus.py`,
  `app/tests/test_store.py`, `runner/tests/test_subject_guard.py`,
  `tools/validate_hygiene.py`, the app-tests note in
  `tools/validate_conformance.py`, `app/README.md`,
  `docs/PLAINSIGHT-design.md` (9.34), the handoff, the worklog and its
  archive, this file.

  **Validation.** 482 paired controls, ten more; 23 subject-guard tests, one
  more, with three mutants of its clause seen failing in memory; the hygiene
  self-test gains five YAML cases, two clean cases and a reach case, and
  fails under the old globs and with the merge key read as a key. A second
  model read the diff before the commit, and its fixes again after them. The
  kernel gate and the hook ran on the staged tree under the heavy-run lock.

  **What did not change.** No doctrine, schema, ontology, policy, generated
  file or stored row, and `runner/subject_guard.py` is not edited. No
  KERNEL_GATE entry, Makefile target or hook command is added. Every
  validator refuses what it refused before; the hygiene gate refuses more.

- **2026-11-25. The audit's fixes: a target the standard library cannot split is refused as no route, and five validator refusals name what was refused and the legal moves (amendment 9.33).**

  **What changed.** A request target `urllib.parse.urlsplit` refuses is
  answered 404, ROUTE_NOT_FOUND, with no fault logged, where it was answered
  500 as SERVER_FAULT. LM_LAYER_UNUSED, LM_CONFIDENCE_INCONSISTENT,
  LM_PRODUCER_INDEX_DRIFT, CORPUS_EMPTY and the hygiene check's em dash
  refusal name what was refused, the rule and the legal moves, and the
  layer-model self-test pins the words of four of them. Three dead names and
  a stale docstring go, and eleven documentation items are corrected.

  **Which surfaces moved.** `app/http/server.py`, `app/http/acts.py`,
  `app/model/reads.py`, `app/showcase/lib/model.js`,
  `app/showcase/views/status.js`, `app/tests/test_http.py`,
  `tools/validate.py`, `tools/validate_layer_model.py`,
  `tools/validate_hygiene.py`, `tools/validate_authorization.py`, the
  app-tests note in `tools/validate_conformance.py`, the `$comment` of
  `schema/connector-manifest.schema.json`, `README.md`, `CONFORMANCE.md`,
  `app/README.md`, `conformance/connector-harness/README.md`,
  `docs/PLAINSIGHT-design.md` (9.33), the handoff, the worklog and its
  archive, this file.

  **Validation.** 472 paired controls, one more; the layer-model self-test at
  66 cases, four more. A Fable 5.2 read returned READ WITH FINDINGS with no
  must-fix; its four should-fixes and three of its text nits are taken. The
  kernel gate and the hook ran on the staged tree under the heavy-run lock.

  **What did not change.** No schema constraint, doctrine, policy, ontology
  or generated file, and no stored row. Every validator refuses what it
  refused before; only the texts and one traceback, now a refusal, differ.
  Nothing is pushed by this commit.

- **2026-11-24. The rest of the P6 read: the page rule before any store is opened, one shape per workspace key, act keys held after focus, three route headers, and four smaller edges (amendment 9.32).**

  **What changed.** A GET under `/api/`, and every write, meets the
  Sec-Fetch-Site rule, and a write its Origin rule too, before the case
  registry is read, so a request a page on another site sent opens no store.
  Each workspace key takes one shape in `kv.SHAPES`. An act key does nothing
  for one second after the window loads, gains focus or is restored, unless a
  pointer has been pressed since. Every response carries
  Cross-Origin-Opener-Policy: same-origin, and of a route's own headers only
  Content-Type, Set-Cookie and Location are sent. An act refused for an
  unknown key names no key, the server binds without a name lookup, the
  notice schema bounds a uuid at 36 characters, and a prose in_course_of on a
  VERIFY is pinned as refused.

  **Which surfaces moved.** `app/http/server.py`, `app/http/routes.py`,
  `app/http/acts.py`, `app/http/notice.schema.json`, `app/refusals.py`,
  `app/store/kv.py`, `app/static/app.js`, `app/static/focusgate.js` (new),
  `app/tests/test_http.py`, `app/tests/test_kv.py`, `app/tests/test_acts.py`,
  `app/tests/test_static.py`, `app/README.md`, `docs/PLAINSIGHT-design.md`
  (9.32), the app-tests note in `tools/validate_conformance.py`, the handoff,
  the worklog and its archive, this file.

  **Validation.** 471 paired controls, twenty-three more. A Fable 5.2 read
  returned COMMIT WITH FIXES; its two must-fixes, nine should-fixes and eight
  of its twelve nits are taken. The kernel gate and the hook ran on the staged
  tree under the heavy-run lock. On 2026-11-25 at 16:34:09 the maintainer kept
  9.28 to 9.32 as built, 9.32's one-second focus gate, narrowest shapes and
  opener policy on every response included.

  **What did not change.** No doctrine, schema, policy, ontology or generated
  file, and no stored row: a workspace row written before this change in a
  shape now refused stays stored and is read back as written. No browser was
  run. A2, A9's number and the acts route's closing of four fields are not
  built. Nothing is pushed by this commit.

- **2026-11-18. An evidence snapshot in the Lineage Drawer, and a less crowded Connections web.**

  **What changed.** The drawer draws an optional `evidence` object as a
  screenshot-like capture frame of the source, eight kinds, with the span or
  field a claim was read from marked, a closed shape the page validates, and
  a provenance note always shown; the server sends none. The web opens at 2
  hops past 40 nodes, draws link labels only for the selected, hovered or
  focused node, and scrolls its seed into view. CI fails when node is absent.

  **Which surfaces moved.** `app/showcase/lib/evidence.js`,
  `app/showcase/views/evidence.js`, `app/showcase/lib/webrules.js` (new),
  `app/showcase/lib/api.js`, `app/showcase/views/lineage.js`,
  `app/showcase/views/connections.js`, `app/showcase/app.css`,
  `app/tests/test_showcase.py`, `.github/workflows/ci.yml`, `app/README.md`,
  `docs/PLAINSIGHT-design.md` (9.31), the app-tests note in
  `tools/validate_conformance.py`, the handoff, the worklog and its archive,
  this file.

  **Validation.** 448 paired controls, forty more. A Fable 5.2 read returned
  COMMIT WITH FIXES; its two must-fixes and seven should-fixes are taken. The
  kernel gate and the hook ran on the staged tree under the heavy-run lock.

  **What did not change.** No server route, response, write, schema, policy,
  doctrine or stored row. No raw capture crosses to LOCAL and none is drawn.
  Nothing is pushed by this commit.

- **2026-11-18. The Lineage Drawer names where data came from and what handled it, and reads as an audit trail.**

  **What changed.** Chain entries name the site or platform an item came
  from, read "probed" for a non-hit, and give the method, the HTTP statuses
  and a marked short digest of the raw bytes; a run names its egress
  identity, machine and manifest hash; a claim names its adapter transform.
  The back chain carries `audit`, one row per step oldest first with the
  claims' reviews, drawn in the showcase as an AUDIT TRAIL block with the
  chain's flags inside it.

  **Which surfaces moved.** `app/model/lineage.py`,
  `app/showcase/views/lineage.js`, `app/showcase/app.css`,
  `app/tests/test_http.py`, `app/tests/test_showcase.py`, `app/README.md`,
  `docs/PLAINSIGHT-design.md` (9.30), the app-tests note in
  `tools/validate_conformance.py`, the handoff, the worklog and its archive,
  this file.

  **Validation.** 408 paired controls, twelve more. A Fable 5.2 read returned
  COMMIT WITH FIXES; its seven should-fixes are taken. The kernel gate and the
  hook ran on the staged tree under the heavy-run lock.

  **What did not change.** No route, write, schema, policy, doctrine or
  stored row. No line quotes a value that can carry a case value; the full
  locator, a claim's value and the argv template stay where they were. The
  classic front end ignores the new field. Nothing is pushed.

- **2026-11-18. Three reading aids in the showcase: the key to the lines above the web, the Guide button's ? key, and a top bar that keeps the case id and the word SYNTHETIC whole and fits a phone.**

  **What changed.** Connections draws its key to the lines above the web. The
  Guide button reads Guide [?] and the guide lists its own key. The case id
  no longer wraps and the search box gives way instead of covering the
  SYNTHETIC chip; at 1100 pixels and below the chip drops its trailing words
  and keeps the word SYNTHETIC; at 720 pixels and below the Guide button
  drops its ? mark and the analyst's name drops to its initials.

  **Which surfaces moved.** `app/showcase/app.css`, `app/showcase/app.js`,
  `app/showcase/views/connections.js`, `app/tests/test_showcase.py`,
  `app/README.md`, `docs/PLAINSIGHT-design.md` (9.29), the app-tests note in
  `tools/validate_conformance.py`, the handoff, the worklog and its archive,
  this file.

  **Validation.** 396 paired controls, twelve more. A Fable 5.2 read returned
  COMMIT WITH FIXES; its four should-fixes are taken. The top bar was
  measured at 375 pixels in a browser. The kernel gate and the hook ran on the
  staged tree under the heavy-run lock.

  **What did not change.** No route, write, data source, storage, host,
  refusal code or server rule. The 720-pixel rule that hides the chip
  predates this change, and the case strip still states the synthetic corpus.
  LOCAL_ACTS stays False. Nothing is pushed.

- **2026-11-18. The P6 read's A1, A3, A4, A10 and A15: the egress guard compares what can carry a case value, the session cookie is read pair by pair, every text field opts out of writing suggestions, and a port outside the range and a uuid followed by a newline are refused.**

  **What changed.** The egress guard compares a held value with a request
  target's parts other than a route's own words (`routes.request_parts`), a
  whole target whose path matches no route or whose query the route's shapes
  refuse, a header's name unless it is one the routes send, a header's value
  unless it is a Content-Type the routes name or the session cookie, a
  Location's parts, a refusal's detail, the title, a route's own error body,
  and a notice's parts other than its schema's words. It compared the whole of
  each, so a held ordinary word stopped a file, the session cookie, a refusal
  or a notice kind for every case. The token is read from the Cookie header
  pair by pair, so a cookie another app on 127.0.0.1 set no longer stops every
  write. Both helpers set writingsuggestions="false". bind_server refuses a
  port outside 0 to 65535 with BIND_REFUSED_PORT; `db.UUID_RE` ends in \Z.

  **Which surfaces moved.** `app/http/guard.py` (docstring),
  `app/http/routes.py`, `app/http/server.py`, `app/http/notices.py`,
  `app/store/db.py`, `app/static/app.js`, `app/showcase/lib/dom.js`,
  `app/tests/test_http.py`, `app/tests/test_static.py`, `app/README.md`,
  `docs/PLAINSIGHT-design.md` (9.28), the app-tests note in
  `tools/validate_conformance.py`, the handoff, the worklog and its archive,
  this file.

  **Validation.** 384 paired controls, thirteen more. A Fable 5.2 read
  returned two must-fixes, both taken. The new checks, test_static.py and
  the HTTP and static controls passed after the fixes; the kernel gate and
  the hook ran on the staged tree under the heavy-run lock.

  **What did not change.** No doctrine, contract, schema, policy, ontology,
  corpus or connector. No refusal code, route, query shape or write rule of
  9.27, and not DISCARD_SECONDS. What the guard holds. A refusal's detail and
  the deep dive's body still compare a server word whole. LOCAL_ACTS stays
  False. Nothing is pushed.

- **2026-11-17. The HTTP boundary's follow-up: the held-port check reads the error's code, and four statements are narrowed to what the code and the platforms do.**

  **What changed.** The check that a held port is refused reads the
  refusal's detail whole, the port and an error name from errno.errorcode
  or "errno N", and the refusal's text, which must say the platform refused
  the bind; two new controls put the platform's message in the detail and
  restore the old text. BIND_REFUSED_PORT's what, rule and second move,
  `app/README.md`, the server's docstrings and amendment 9.27 say a port the
  platform refuses to bind is refused, and the README names the ports it
  binds; the notice stream's exception to the discard is stated as the code
  takes it; the Makefile and the pre-commit hook's comment say the
  application's tests take about eleven minutes.

  **Which surfaces moved.** `app/tests/test_http.py`, `app/refusals.py`,
  `app/http/server.py` (docstrings only), `app/README.md`,
  `docs/PLAINSIGHT-design.md` (9.27), `Makefile` and `.githooks/pre-commit`
  (comments only), the app-tests note in `tools/validate_conformance.py`,
  the handoff, the worklog and its archive, this file.

  **Validation.** 371 paired controls, two more; test_http.py passed and
  the six bind controls failed under their breakers, under the heavy-run
  lock. A Fable 5.2 read of the change, COMMIT AFTER NAMED FIXES, one
  wording must-fix and six should-fixes, all taken; a Fable 5.2 confirming
  read of that delta, COMMIT AS IS, three should-fixes, all taken. The
  kernel gate and the pre-commit hook on the staged tree under the lock.

  **What did not change.** No code on a request's path; the server's code is
  the same once its docstrings are set aside. No route, store row, doctrine,
  schema, spec, policy or ontology. `LOCAL_ACTS` stays False. Nothing is
  pushed.

- **2026-11-17. The HTTP boundary: a write is authorized by the page that sent it, its refusal reaches that page, and every text field keeps what is typed into it on this machine.**

  **What changed.** The server refuses a POST or PUT before any byte of its
  body is read unless its Origin, when present, is its own, its
  Sec-Fetch-Site, when present, is same-origin or none, its cookie carries the
  launch token, compared as bytes, and its Content-Type is application/json
  (ORIGIN_REFUSED, TOKEN_REFUSED, CONTENT_TYPE_REFUSED). After any answer
  written while a declared body is unread, except a notice stream the server
  stops, it half-closes and reads the body away unparsed, at most 8192 bytes
  and for at most DISCARD_SECONDS, one second, so that the refusal reaches a
  client whose body trails its head; the one second is a reading that waits
  on the maintainer. A Host, Origin, Sec-Fetch-Site, Content-Type, Cookie or
  Content-Length sent on two lines admits nothing. The cookie is named for the
  bound port, every response carries Cross-Origin-Resource-Policy and a
  Permissions-Policy, the CSP adds form-action 'none', a route's header cannot
  replace a security header, and an exception outside the dispatcher prints no
  traceback. The listening socket is bound for exclusive use where the
  platform offers it and with SO_REUSEADDR on elsewhere, never with port
  reuse, and a bind the platform refuses is reported as BIND_REFUSED_PORT
  with its moves. Every input and textarea of both front ends turns off
  spellcheck, autocomplete, autocapitalize, autocorrect and translation, and
  both pages carry the notranslate meta. The deep-dive route's text is held to
  the application's environment by a check. Amendment 9.27 records all of it
  and the five items left unbuilt.

  **Surfaces moved.** `app/http/server.py`, `app/refusals.py`,
  `app/static/app.js`, `app/static/index.html`, `app/showcase/index.html`,
  `app/showcase/lib/dom.js`, one variable's name in
  `app/showcase/views/timeline.js`, `app/tests/served.py`,
  `app/tests/test_http.py`, `app/tests/test_static.py`,
  `app/tests/test_showcase.py`, `app/README.md`, `docs/PLAINSIGHT-design.md`,
  the app-tests entry's note in `tools/validate_conformance.py`, the handoff,
  the worklog and its archive, this file.

  **Validation.** 369 paired controls in the application's suite, 100 more
  than at `59cb0cf`; every control of the three changed test modules was seen
  failing under its breaker. The application suite: 568 passed and 1 skipped,
  the Postgres apply. The four write checks passed twenty times with the test
  client's body 50 ms late, and failed every time with the plain close
  restored. 41 hand mutants under the lock on 2026-11-16, 39 killed, and 16
  hand mutants of the changed lines on 2026-11-17, all killed; the worklog
  states the two that survive. Reads of the build on 2026-11-14 and
  2026-11-15, a Fable 5.2 read of the rework on 2026-11-16 whose six
  should-fixes are all taken, and a Fable 5.2 confirming read of their
  delta on 2026-11-17, COMMIT AS IS: test_http.py passed on Windows and on
  Linux with Python 3.12, where 96 of its 98 controls failed under their
  breakers and 2 skipped with their reasons, and four small should-fixes
  are left as follow-ups. The kernel gate and
  the pre-commit hook on the staged tree under the heavy-run lock.

  **What did not change.** No route is added or removed, and the store, the
  corpus and every stored row are untouched. `LOCAL_ACTS` stays False, so no
  act lands on LOCAL, and the deep dive dispatches nothing. No doctrine,
  schema, spec, policy, ontology or validator logic;
  `tools/validate_conformance.py` changes in the app-tests note only. No
  browser and no CI ran. Nothing is pushed.

- **2026-11-16. RT-11 amended: no override lifts the halt.**

  **What changed.** RT-11's body argued for and described an override entry in
  the ledger while the pin's RT-11 row read "No override", and
  `policy/retention.yaml` held the conflict as the open entry U-17 from
  2026-10-01. On 2026-11-14 the maintainer was asked "Which way on RT-11's
  override?" with a paper of four options and selected "No override". RT-11's
  two override paragraphs are replaced by one: nothing but a passing
  `verify_shred` lifts the halt, a shred that cannot be completed keeps every
  new run blocked, and changing that is an amendment to the criterion.
  `doctrine/DOCTRINE_STATUS.md` gains a Ratified row dated 2026-11-14 and the
  decision in the maintainer's terms. The policy compiles `override: none`,
  records no override act in the ledger, and U-17 leaves the open entries.
  `tools/validate_retention.py` pins every key of the halt block by value,
  the override as the value none and the citation and both reasons as text.
  It requires the ledger's recorded acts to be a list, closes it to three
  names, none more than once, with the clearing act required and pinned
  whole, and reports a drift in each place with its own moves. The check
  holds the freeze and disclosure export acts by name only and reads no
  other part of the policy for an override, which RT-11 now says.

  **Surfaces moved.** `doctrine/RETENTION.md` (RT-11 and its marker),
  `doctrine/DOCTRINE_STATUS.md`, `policy/retention.yaml`,
  `tools/validate_retention.py`, the handoff, the worklog and its archive,
  this file.

  **Validation.** `validate_doctrine` reads 58 criteria, `validate_hygiene`
  exits 0, and the pin reader's self-test reads 35 cases. The retention
  self-test holds 205 deliberate breaks, all refused, 181 by the expected code
  alone, where it held 184 and 161. A second model read the first version and
  found that the new sentence claimed a refusal the validator did not make and
  that eight mutants survived; both were fixed before this commit. A second
  model then read the rework twice. Its first read found the halt block's
  citation and reasons open to any value, which is closed by pinning them;
  its second returned go with all ten findings closed and five smaller items,
  each taken. Its mutants and crafted policies, and this session's 50 hand
  mutants of the final tree, are in the worklog entry. The kernel gate and the
  pre-commit hook on the staged tree under the heavy-run lock.

  **What did not change.** `--policy` still exits 1 as UNRATIFIED alone,
  because the policy carries no dated row as a whole. No dispatcher exists, so
  no running halt is read. U-03, who may author the clearing, stays open. The
  per-criterion RT-11 row is unchanged. No schema, spec, ontology, runtime or
  application code. Nothing is pushed.

- **2026-11-14. Slice 4: the COLLECTION board on key 5, an RT-11 line that states its evidence, a verify that exits 1 on an open row with no case database, and routes that read a case under the registry's spelling.**

  **What changed.** GET `/api/cases/{case}/collection` serves a board for one
  case, and key 5 opens it in the classic front end. Its rows are the
  checkout's connector manifests, each UNVERIFIED with the reason that LOCAL
  executes no connector (EG-1). The case's CONNECTOR_HEALTH events are shown as
  dated records and never as the present state, and a record naming a
  connector the checkout does not carry is listed apart. The RT-11 line in the
  header and on the case list names the case's short id, the event's time and
  the failed check, says this build reads no clearing, and on LOCAL that
  nothing dispatches. `python -m app rebuild --verify` exits 1 with a STORE
  FAULT line when a registry row says open and the case database is gone. The
  HTTP routes read a case under the registry's spelling of its id. Amendments
  9.25 and 9.26 record both, with readings APP-R35 to APP-R38.

  **Surfaces moved.** `app/model/collection.py` (new), `app/model/reads.py`,
  `app/http/routes.py`, `app/http/server.py`, `app/store/ingest.py`,
  `app/__main__.py`, `app/static/app.js`, `app/static/views/collection.js`
  (new), `app/static/keymap.json`, two sentences of
  `app/showcase/views/tools.js`, `app/tests/test_collection.py` (new),
  `app/tests/test_controls.py`, `app/tests/test_http.py`,
  `app/tests/test_spine.py`, `app/README.md`, `docs/PLAINSIGHT-design.md`, the
  app-tests entry's note in `tools/validate_conformance.py`, the handoff, the
  worklog and its archive, this file.

  **Validation.** Twenty checks with fifty-five controls in
  `app/tests/test_collection.py`, one check with three controls for the
  routes and two controls for the verify, each seen failing on the assertion
  that names its mechanism. A second model read the first build and found three
  false outputs and five lesser defects, all fixed before this commit. The
  hand-mutant battery: 128 mutants under the lock. The first 108 ran before these records were written, on the slice's tree before its merge onto the showcase commit: 107 were killed and one survived, which made the COLLECTION route answer as LOCAL whatever the application says. No check held a route to the application's environment, because every store that opens today is LOCAL. A check with two controls now sets another environment on the running application. That mutant, two more of its kind for the case list and the header, the other thirteen mutants of the three files that differ between that tree and this one, and the last 18 run on this tree in the same lock hold as the kernel gate, with the commit waiting on every one being killed. The kernel gate and the pre-commit hook on
  the staged tree under the heavy-run lock.

  **What did not change.** No connector runs and no health state is computed:
  the board reads declarations and recorded events. No dispatch path reads the
  halt. The showcase front end does not read the new route, and two of its
  sentences now say so. No doctrine, schema, policy, spec or tool logic.
  Nothing is pushed.

- **2026-11-14. A second front end, the showcase, beside the classic one, with a display overlay and a case pack.**

  **What changed.** `python -m app serve --ui showcase` serves `app/showcase/`,
  a profile page in seven tabs with the Lineage Drawer, over the same routes
  and API. The classic front end stays the default. `--overlay PATH`, with the
  showcase only, serves a file of fictional display stand-ins that the page
  draws over the corpus's placeholders, and a case pack in that file answers
  every API request for one fictional case in the page, so nothing reaches the
  store. `app/http/overlay.py` refuses a file that is not fictional by
  construction, and one that sits inside the store or any git working tree.
  Amendment 9.24 records the eight departures from the design and the
  maintainer's ruling of 2026-11-14 that it stands as a second front end
  beside the classic one.

  **Surfaces moved.** `app/showcase/` (new, 19 files), `app/http/overlay.py`
  (new), `app/http/routes.py`, `app/http/server.py`, `app/__main__.py`,
  `app/tests/test_showcase.py` (new), `app/tests/test_controls.py`,
  `app/README.md`, `docs/PLAINSIGHT-design.md`, the app-tests entry's note in
  `tools/validate_conformance.py`, the handoff, the worklog and its archive,
  this file.

  **Validation.** Seven checks with twenty-nine controls, each seen failing
  under its breaker; two of the checks run the page's request layer and its
  statements of source under node. A second model read the front end on
  2026-11-13, and another read the overlay reader, the server-side changes and
  the page's case-pack path on 2026-11-14; that read's five findings are fixed
  in this commit. The kernel gate and the pre-commit hook on the staged tree
  under the heavy-run lock.

  **What did not change.** The classic front end, which stays the default; the
  case and act routes of the API and what they answer; the store, which a
  display file never enters; the corpus. Whether the 11-02 idiom becomes the
  design's direction is the maintainer's separate decision. The display files
  live outside the repository and are not part of this commit. Nothing is
  pushed.

- **2026-11-12. The verify copies held cases only, and a migration refuses a store holding a case that is not held.**

  **What changed.** `replay_into` has two uses, kept apart by `held_only`.
  `python -m app rebuild --verify` copies and compares held cases only, names
  the rest as NOT HELD and says how many it did not compare, so a store holding
  a case whose database is gone no longer stops it with an uncaught error. The
  migration use refuses such a store with MIGRATION_CASE_NOT_HELD before
  writing. Option B2 of the amendment 9.21 paper, on the maintainer's click;
  amendment 9.23 records it.

  **Surfaces moved.** `app/store/replay.py`, `app/__main__.py`,
  `app/refusals.py`, `app/tests/test_spine.py`, `app/README.md`,
  `docs/PLAINSIGHT-design.md`, the app-tests entry's note in
  `tools/validate_conformance.py`, the handoff, the worklog and its archive,
  this file.

  **Validation.** Two checks with their controls, each seen failing; the
  kernel gate and the pre-commit hook on the staged tree under the heavy-run
  lock.

  **What did not change.** `rebuild`; what a migration carries for a closed
  case, which waits on the shred's design; the verify's exit code; every
  stored row. Nothing is pushed.

- **2026-11-12. Rule 1 of AGENTS.md section 5 becomes a pre-push hook, and rule 3 reads the ten-minute line per check.**

  **What changed.** `.githooks/pre-push` runs the new `tools/push_rule.py`,
  which refuses a push unless the environment variable `PLAINSIGHT_PUSH_CASE`
  names a written case that names the new tip of every ref the push updates,
  as a hex prefix of at least seven characters, and every ref it deletes, by
  its full name standing alone. A tip carries its history, so the case need not
  list the commits beneath it. It refuses a ref line it cannot read, and it
  never prints the remote's address. Its `--self-test` plants each refusal in
  memory, then pushes from a scratch repository through the real hook into a
  scratch bare repository: 25 checks, 8 of them through the hook, two-ref
  pushes among them. The self-test joins the kernel gate as
  `push-rule-self-test`, the pre-commit hook's self-test loop, `make
  preflight`, a new `make validate-push-rule` and a named CI step. `AGENTS.md`
  section 5 rule 1 names the mechanism and its limits, and rule 3 records the
  maintainer's per-check reading of the estate's ten-minute line.

  `tools/validate_divergence_register.py`'s self-test builds its scratch git
  repository with every GIT_ variable removed. git commit exports GIT_DIR and
  GIT_INDEX_FILE to a pre-commit hook in a worktree, and under them the
  scratch `git init` re-initialized this repository and set `core.bare` true
  in its shared config, on the first attempt to commit this change. A new
  break, the scan run under a worktree hook's variables naming a decoy
  repository, asserts the decoy's config and index are unchanged: 40 breaks.

  **Surfaces moved.** `tools/push_rule.py` and `.githooks/pre-push`, both new;
  `tools/validate_conformance.py`, `tools/validate_divergence_register.py`,
  `.githooks/pre-commit`, `Makefile`,
  `.github/workflows/ci.yml`, `AGENTS.md`, `CONFORMANCE.md`, the handoff, the
  worklog and its archive, this file.

  **Validation.** The self-test; sixteen mutants of the tool and the hook, each
  seen failing; a second-model read, which found a deletion check that matched
  a substring and four weakenings the first self-test missed, all fixed before
  the gate; hygiene and both diff checks; the kernel gate and the pre-commit
  hook on the staged tree under the estate's heavy-run lock.

  **What did not change.** CI's job, its triggers and every step but the new
  one; every other gate entry; every doctrine, schema, policy, ontology, spec,
  corpus, connector and application file. `git push --no-verify`, a checkout
  whose `core.hooksPath` is unset and a worktree at a commit older than the
  hook still push, so the hook stops an accidental push and not a deliberate
  one. Nothing is pushed.

- **2026-11-11. AGENTS.md adopts the estate's GitHub usage rules.**

  **What changed.** `AGENTS.md` section 5 gains "Amended 2026-11-11: GitHub
  usage and the Actions budget": local commits only until the maintainer
  lifts it, local checks first, batched pushes, no cascade re-gating, no
  re-run without a cause, and the cost stated before every push. Made as a
  local commit; nothing is pushed.

  **Surfaces moved.** `AGENTS.md`, the handoff, the worklog and its archive,
  this file.

  **Validation.** Hygiene and both diff checks; the kernel gate and the
  pre-commit hook on the staged tree.

  **What did not change.** No tool, gate entry, hook command or workflow. CI
  still runs on every push and pull request.

- **2026-11-11. The extraction tool reads a message from another session as received.**

  **What changed.** `tools/since_last_record.py` reads a text for a message
  from another session before it reads the record's flags, because this
  harness delivers such a message on a record flagged isMeta, which the tool
  had counted as a harness notice. Its self-test plants that record.

  **Surfaces moved.** The tool, one sentence of `AGENTS.md` section 5, the
  handoff, the worklog and its archive, this file.

  **Validation.** The tool's self-test, 23 checks; a mutant with the old order
  failing 4 of them; hygiene and both diff checks; the kernel gate and the
  pre-commit hook on the staged tree.

  **What did not change.** No doctrine, spec, schema, policy, ontology or
  corpus file, no gate entry or hook command.

- **2026-11-11. The handoff's row for tools/validate_retention.py names its commit.**

  **What changed.** The row read "Touched in :" since the records commit of
  2026-10-28 emptied "this commit"; it now names `8583132`, the commit whose
  change it describes.

  **Surfaces moved.** The handoff, the worklog and its archive, this file.

  **Validation.** Hygiene and both diff checks; the kernel gate and the
  pre-commit hook on the staged tree.

  **What did not change.** No governed artifact, tool, test, gate entry or
  hook command.

- **2026-11-11. The retention sweep reads the pin only when a refusal needs it, and item 7's open findings close.**

  **What changed.** `runner/retention_sweep.py` reads the pin of record only
  when a refusal needs it, so no run depends on the pin reader; a registry
  state the schema does not name is reported and exits 1 where it raised a
  KeyError; the run's decision and its write are two functions.
  `runner/verify_shred.py` reads a case id under any letter case. The four
  behaviours item 7's third read found without a control now have one each.
  Design amendment 9.22.

  **Surfaces moved.** The two runner modules, `app/tests/test_retention_sweep.py`,
  `app/README.md`, the design record, the app-tests gate entry's description,
  the handoff, the worklog and its archive, this file.

  **Validation.** The second-model reads of patches A and B; the application
  suite with A to D, 328 passed and 1 skipped; every new control seen failing
  at its line; hygiene and both diff checks; the kernel gate and the
  pre-commit hook on the staged tree.

  **What did not change.** The sweep deletes nothing and verify_shred reports
  no pass. No doctrine, spec, schema, policy, ontology or corpus file, no gate
  entry or hook command.

- **2026-11-11. The store writes only into a held case.**

  **What changed.** Every entry point that writes into a case refuses a case
  the registry does not hold open (CASE_CLOSED_TO_WRITES): `ingest_batch` for
  events of every origin, before the stored log is read; the HTTP routes that
  write, the acts and the workspace store, with a 409; and `rebuild`, which
  rebuilds only held cases and names each one it leaves alone. A batch under
  another spelling of an open case's id is refused (CASE_ID_SPELLING_DIFFERS).
  A registered case is attached without create, its file is read again after
  the attach and under the write lock, and a refused first batch keeps a case
  database another ingest registered. Design amendment 9.21.

  **Surfaces moved.** `app/store/ingest.py`, `app/store/replay.py`,
  `app/store/kv.py`, `app/http/routes.py`, `app/http/server.py`,
  `app/refusals.py`, `app/__main__.py`, `runner/retention_sweep.py`'s
  `is_held`, five test modules, `app/README.md`, the design record, the
  app-tests gate entry's description, the handoff, the worklog and its
  archive, this file.

  **Validation.** Four second-model reads; the application suite, 316 passed
  and 1 skipped; every new control seen failing at its line; hygiene and both
  diff checks; the kernel gate and the pre-commit hook on the staged tree.

  **What did not change.** No doctrine, spec, schema, policy, ontology,
  synthetic or corpus file, no gate entry or hook command, and no PSE wire
  code.

- **2026-11-11. SS-14 item 3 states the adapter check that exists, and CONFORMANCE.md's DECLARE paragraph names it and the must-fail walk.**

  **What changed.** `doctrine/SUBJECT_SELECTION.md` SS-14 item 3 no longer
  says its check does not exist. It states what `tools/validate_manifest.py
  --all` reads and refuses for the item, where it runs, and that a pass is no
  finding that a connector writes nothing, since the check cannot see a read
  the subject can observe. `CONFORMANCE.md`'s DECLARE paragraph adds the
  adapter check and the must-fail walk. The maintainer accepted both texts on
  2026-11-11 and ruled on five more items, which the worklog records.

  **Surfaces moved.** One doctrine paragraph, one paragraph of
  `CONFORMANCE.md`, the worklog and its archive, the handoff, this file.

  **Validation.** `tools/validate_doctrine.py`, hygiene and the pin of record's
  self-test on a scratch export; the kernel gate and the pre-commit hook on the
  staged tree.

  **What did not change.** No rule, criterion, stamp or row of
  `doctrine/DOCTRINE_STATUS.md`. No tool, gate entry, hook command, schema,
  policy, ontology, spec or corpus file.

- **2026-11-10. The manifest gate walks a must-fail folder and reads a connector's command template and adapter for a write.**

  **What changed.** `tools/validate_manifest.py` closes the two gaps item 8 of
  the 2026-10-28 list named. The first is a must-fail walk. `--all` now also
  reads `conformance/connector-harness/must-fail/`: every `*.manifest.yaml`
  there goes through `check_manifest`, and the one code its sibling `.expect`
  file names must be among the findings. A must-fail manifest that refuses
  nothing, or not that code, is `MANIFEST_MUST_FAIL_PASSED`. An `.expect` that
  is absent, empty, holds more than one word or names no code of the tool is
  `MANIFEST_MUST_FAIL_EXPECT_ABSENT`. Every other entry of the folder but its
  README is `MANIFEST_MUST_FAIL_UNREAD`, and a folder that is missing or holds
  no manifest is `MANIFEST_MUST_FAIL_ABSENT`, so a fixture cannot leave the
  walk by being renamed, moved or deleted. The first fixture,
  `retain-disposition`, is the self-test's baseline manifest with a bystander
  disposition of `retain`, the manifest fixture SS-10's last paragraph asks
  for. It holds placeholders only.

  The second is an adapter check under SS-14 item 3. The manifest's
  `command_template` is read as a command line, and where a connector
  directory holds `adapter.py` that file is parsed with `ast` and never
  imported or executed. Refused under `MANIFEST_ADAPTER_WRITE_VERB`: a call
  or a reference to `.post`, `.put`, `.patch` or `.delete` on `requests` or
  `httpx`, on a client object the file binds, or on an object read as a
  client because its name ends in session or client; a `.request`, `.stream`
  or `.build_request` call, or a `Request` object, whose method is a literal
  other than GET or HEAD; a `urllib` request that carries a body; and a
  command line that asks for a write, by a method flag or, after a token that
  names curl or wget, by a body flag. The template exempts nothing. An
  adapter that is not readable Python is `MANIFEST_ADAPTER_UNREADABLE`. What
  the check can see it is not reading is printed as NOT READ, under `--quiet`
  too, and is never refused. Readings MF-R18 to MF-R22 in the tool state the
  rules, the false refusals they keep and the shapes five second-model reads
  found passing without a word.

  The pre-commit hook's refusal sentence now names the adapter, the must-fail
  folder and SS-14 item 3. The manifest entry of the kernel gate describes
  both checks. `connectors/sherlock/tests/test_sherlock_adapter.py` gains a
  test that no two sites of the pinned site facts share a platform token,
  with a control that plants a collision and runs in the suite.
  `AGENTS.md` section 5 says what the manifest check now covers, amendment
  9.20 of the design record states the adapter check for a connector author,
  and the gameplan's register row for the tool names both checks.

  **What did not change.** No doctrine, spec, schema, policy, ontology,
  synthetic, generated or corpus file. No kernel gate entry and no hook
  command is added: the manifest entry and the hook's existing command run
  both checks. `connectors/sherlock/manifest.yaml` and its adapter are as
  they were, and the adapter passes with one call printed as NOT READ, a
  `subprocess.run` whose argv is built at run time. The adapter check is a
  shape check over names and literals in one file: a pass is no finding that
  a connector writes nothing, and the design's live canaries, the dispatch
  scanner and the subject gate remain the controls on what a connector does.
  A NOT READ line shows in a direct run and in the pre-commit hook, and not
  in the kernel gate's listing, in CI or in the DECLARE rung of
  `tools/validate_connector_conformance.py`. A literal OPTIONS is refused
  although RFC 9110 calls the method safe (MF-R22). The name rules are read
  without scope and can refuse an object that is no HTTP client (MF-R19),
  and the word curl given to another program as an argument can be refused
  (MF-R21). Each of those four is the maintainer's to decide. Nothing here
  widens who can be collected on: the walk proves a refusal, and the adapter
  check only moves a connector between refused, NOT READ and passing.
  PSE has no tag.

  **Validation.** `--self-test`: 77 breaks refused by their own codes, 11
  permits held, 286 controls held, with the check's tables copied into the
  self-test and one plant built for each entry. A battery of 146 mutants of
  the tool, each run through its own self-test under the heavy-run lock:
  146 of 146 killed. The adapter plants agree on Python 3.11, 3.12, 3.13 and 3.14.
  Five reads by a second model, each rerun by the session; the fixes made
  after the fifth were read by no second model. The kernel gate on the
  committed tree under the heavy-run lock; the rest in the worklog entry of
  2026-11-10 on item 8.

- **2026-11-10. The top five commits of `main` are rewritten to take a personal address out of their committer fields, and CI refuses such an identity.**

  **What changed.** Pull requests 40 to 44 were landed on 2026-11-09 with
  GitHub's rebase merge. That merge writes a new commit whose committer is the
  merging account's own name and commit email, and the email was the
  operator's personal address, which the rewrite of 2026-09-07 had taken out
  of every commit before the repository was public. The address was the
  committer of exactly those five commits, the top five of `main`, and of no
  other, and it was in no tracked file. On 2026-11-10, on the operator's
  clicks, `main` and the four merged branches that held those commits were
  force-pushed, each with a lease on the value it held, to the commits the
  pull requests themselves had carried, put back in order above `04b358f`:
  `8507464` became `66f1431` (pull request 40's own head, unchanged),
  `6bb3c16` became `8933b95`, `c54ea6c` became `37f1431`, `48897c7` became
  `599e9d3` and `9f39b1a` became `69dd29b`. Each new commit has the tree,
  author, dates and message of the one it replaces and the no-reply address
  as committer. `.github/workflows/ci.yml` gains the step "Commit identities
  are no-reply addresses". It reads every author and committer address in the
  history of the pushed head, or of a pull request's own head, refuses with
  COMMIT_IDENTITY_NOT_NO_REPLY when one is not a GitHub no-reply address, and
  prints commit hashes and never an address. The handoff's landing rule now
  names the route: a fast-forward push of the reviewed head after its CI is
  read, never GitHub's rebase or squash merge.

  **What did not change.** No file: the old tip and the new tip of `main`
  share one tree, and this commit touches no doctrine, spec, schema, policy,
  ontology, synthetic, generated, corpus, tool, hook or runtime file, no
  kernel gate entry and no hook command. The worklog entries of 2026-11-09
  still cite `8507464` and `6bb3c16`, since a process record is not restyled;
  this entry and the worklog entry of 2026-11-10 translate them. The rewrite
  does not reach a clone made between the first of the five merges and the
  force-push, the head refs of pull requests 41 to 44, which still reach four
  of the old commits, or the old commits themselves, which GitHub serves by
  hash until it collects them. Removing those is a request to GitHub Support
  that is the operator's to send. The new CI step runs after a commit exists,
  so it finds a wrong identity at the first push and does not prevent one.
  PSE has no tag.

  **Validation.** Before the push: a rebuild script with 30 checks, run twice
  with the same hashes, and a push with a wrong lease and a plain push, both
  refused by GitHub. After it: every ref on GitHub read back, with no branch
  reaching the address, and CI on `main` and the four branches green on all 26
  steps. The new step's own script, run as CI runs it: refused on the old tip,
  listing the five commits, and passed on the new tip. The kernel gate on the
  committed tree under the heavy-run lock; the rest in the worklog entry of
  2026-11-10.

- **2026-11-09. Step 11 drafted refusing: the retention sweep with its heartbeat, and verify_shred's five checks.**

  **What changed.** `runner/retention_sweep.py` reads every registry row and
  decides before it writes anything. A case is held when the registry says open
  and its case database is present; any other case is listed as not held and
  gets no heartbeat. A row that says open for a case whose database is absent
  makes the run exit 1. A held case whose `retain_until` or `frozen_until`
  cannot be read as a date is refused (SWEEP_REFUSED_DATE_UNREADABLE) and the
  run exits 1. A case is due from the instant `retain_until` names. A held case
  past `retain_until` whose freeze is in force is skipped and said so (RT-17).
  Every other held case past `retain_until` is stated as due with RETENTION.md
  section 9's order and refused at its first step
  (SWEEP_REFUSED_FINDING_CHECK_PENDING, then SWEEP_REFUSED_LOCAL_STORE, then
  SWEEP_REFUSED_POLICY_UNRATIFIED, then SWEEP_REFUSED_SHRED_NOT_BUILT); a run
  that refuses a due case exits 0, which reading RS-R2 states. The sweep then
  appends one SYSTEM_EVENT SWEEP_HEARTBEAT per held case through the door
  (producer runner-sweep, next_due read from the policy's daily cadence). A
  heartbeat the door refuses is reported with the door's refusal and its legal
  moves, the run exits 1, and a run that wrote no heartbeat says so. The sweep
  deletes nothing and writes no SHRED_RECEIPT or SHRED_FAILED.
  `runner/verify_shred.py` runs RT-9's five checks as dated facts with the
  outcomes PASS, FAIL and NOT RUN. Check 1 reads no path and fails as not_found,
  because what designates a witness is undecided (SR-U1). No object on disk is
  not run while the store records no count to compare (SR-U1). Check 3 fails
  before it opens anything when a file SQLite keeps beside the case database is
  on disk (-journal, -wal or -shm), because a rollback journal or a write-ahead
  log can hold pages of the case. Zero rows, an object the schema still lists,
  any query error that is not a table gone, and a database that cannot be read
  are not absence. The tombstone and a receipt row after the case's last
  stratum-1 event are both required, and a receipt hash with no stated preimage
  is not run (U-09). A missing canary or inventory is not run (U-11). Checks 1,
  2 and 4 have no passing path, so no run reports a verified shred, and the
  program refuses to report a pass while the fixture is unstamped
  (VERIFY_SHRED_UNRATIFIED). It refuses a case the store never held and a canary
  that is the case under verification. The case header renders the heartbeat as
  RT-12's consequence, read only from a heartbeat whose time is not after now,
  with the latest run taken by time and then by arrival (`app/model/reads.py`
  sweep_state and sweep_line, `app/http/routes.py`, `app/static/app.js`). A
  heartbeat row that lacks a ts, a seq or an object payload does not make the
  line raise. The line's text carries no mark; `app/static/app.css` writes the
  mark on the server's flag, as it does for the retention line. Eight refusal
  codes; amendment 9.19; readings RS-R1 to RS-R8 in the docstrings;
  `app/tests/test_retention_sweep.py` (14 checks, 44 controls) in
  `test_controls.py`; the gameplan's two register rows note the drafts.

  **What did not change.** Nothing is deleted anywhere. The heartbeat is the
  only write: one appended event, and the door's projector raising that case's
  `case_rollup` counters in place. No doctrine, spec, schema, policy, ontology,
  synthetic or corpus file; `policy/retention.yaml` and the shred fixture stay
  unstamped and their self-lints refuse as before. No kernel gate entry changed
  state: retention-finding stays PENDING, and the gameplan's Step 11 done-when
  (a CI test that shreds a past-due case and passes all five checks) is not met
  and is not claimed. No ledger, no receipt, no shred. PSE has no tag.

  **Validation.** The application suite, with every new control seen failing its
  check; four second-model reads before the commit, with a disposition for each
  claim in the session record; the kernel gate on the committed tree under the
  heavy-run lock; the rest in the worklog entry of 2026-11-09. Four behaviours
  the two modules state have no control of their own, and three of check 3's
  controls fail on wording alone; `app/README.md` names them.

- **2026-11-09. The application's slice 3: analyst acts through the door, the Merge Sheet, the review strip, and the runner's watchdog.**

  **What changed.** POST `/api/cases/{case}/acts` mints one ADJUDICATE_EVENT
  (VERIFY, DISPUTE, NOTE, QUESTION, IGNORE, REVOKE, PROMOTE) or IDENTITY_EVENT
  (CLUSTER, EXCLUDE) per request from a closed body, under the session's
  `--analyst`, and sends it through the same door as a corpus row
  (`app/http/acts.py`, `app/http/routes.py`). `ingest_batch` gains an origin:
  a minted event lands only in a held case; on LOCAL an act lands nowhere until
  the operator sets `LOCAL_ACTS` in `app/config.py` (ACT_LOCAL_PENDING_DECISION,
  reading APP-R31) and then only in a case the registry marks synthetic
  (ACT_LOCAL_SYNTHETIC_CASE_ONLY). The server reads the runtime half of
  ADJUDICATION_REASON_MISSING for IGNORE (ACT_REASON_REQUIRED) and the facts
  the validator cannot see (an item already promoted, a target already revoked,
  a member that is not an entity or a referenced-only node); eight refusal
  codes join `app/refusals.py`. `runner/watchdog.py` closes an open coverage
  interval whose last verification is older than three poll intervals by one
  SYSTEM_EVENT COVERAGE_INTERVAL through the door, as `python -m
  runner.watchdog`, and leaves a row with no recorded verification state open.
  The INSPECTOR lists the adjudications of the selected node's events as
  consequences (`app/model/reads.py`, `app/model/inspector.py`), and the node
  description exposes its creating event. `app/static/views/acts.js` builds the
  eight slice-3 keys: undo as a ten-second cancel window, the review strip in
  the Merge Sheet and the Pivot Bar, and the Merge Sheet; `keymap.json`,
  `app.js` and `app.css` follow, and v toggles marks. Design amendments 9.16,
  9.17 and 9.18 record the departures; readings APP-R31 to APP-R33 are in the
  acts module's docstring. Tests: `app/tests/test_acts.py` (8 checks, 8
  controls) and `app/tests/test_watchdog.py` (3 checks, 4 controls), both in
  `test_controls.py`, which now pairs 103 controls; `test_static.py`'s fourth
  control is replaced, since every key is now built.

  **What did not change.** No doctrine, spec, schema, policy, ontology,
  synthetic or corpus file. No rule of the layer model is copied into the
  server: two members, a seam per member, a note with k, the band's evidence
  classes and the circularity walk stay the validator's. The deep-dive route
  still refuses and `app/` still imports nothing from `runner/`; no
  COLLECT_EVENT or AUTHORIZE_EVENT constructor exists in `app/`. No hook
  command, gate command or CI step changed: the app-tests entry collects the
  two new modules. `LOCAL_ACTS` ships False, so what a LOCAL store may hold is
  unchanged until he decides. Citation into DRAFT, the ARRIVALS rail, the RUNS
  expansion and the COLLECTION panel (slice 4) are not built. PSE has no tag.

  **Validation.** The application suite in the build worktree, 218 passed and
  1 skipped after the second-model review's fixes; the kernel gate on the
  committed tree under the heavy-run lock; the Opus 5.5 verifier's report and
  each finding's disposition in the 2026-11-09 record folder; the rest in the
  worklog entry of 2026-11-09.

- **2026-11-09. The since-last-record extraction's list-of-blocks fix.**

  **What changed.** `tools/since_last_record.py` reads a prompt or content the
  harness wrote as a list of blocks as its text blocks joined, in `_clean`,
  where the committed tool stopped with a traceback on such a record. Its
  self-test gains a planted `queued_command` attachment written as blocks and
  the check that it is read as its text, 21 checks to 22.

  **What did not change.** No classification rule: typed lines, clicks on
  offered actions, selections, harness records, sent and received messages are
  told apart as before, so a transcript the committed tool could read gives the
  same counts. No other tool, doctrine, spec, schema, policy, ontology,
  runtime, synthetic, generated or corpus file; no hook command, gate command
  or CI step. PSE has no tag.

  **Validation.** The committed tool seen failing on a planted record (exit 1,
  `AttributeError` in `_clean`) and the fixed tool reading the same record as a
  queued line; the self-test's 22 checks with 4 controls refusing; hygiene; the
  kernel gate on the committed tree under the heavy-run lock, with its counts
  in the worklog entry of 2026-11-09.

- **2026-11-08. The ontology validator's `--corpus` and `--matchers` modes built.**

  **What changed.** `tools/validate_ontology.py --corpus` reads
  `conformance/must-pass.jsonl` and `conformance/must-fail.jsonl` at the five
  fields `spec/layer-model.yaml` binds to the selector registry and refuses an
  unregistered type, a value off its key's form, a must-fail row expecting
  `SELECTOR_TYPE_UNREGISTERED` that the mode does not refuse for that code alone,
  and a key with no must-pass row whose note does not say so. `--matchers` runs
  the structural half only: calibration flags false while the calibration file is
  absent, every matcher id a connector names declared, every library entry
  complete. Its self-test gained 17 plants. In `tools/validate_conformance.py`
  the `ontology-corpus` entry moved from STUB to IMPLEMENTED; `CONFORMANCE.md`
  sections 3 and 4, the Makefile comment, the gameplan's deferral row and the
  connector validator's rung 3 line follow. Thirteen notes in
  `ontology/selectors.yaml` gain "Unexercised at v0.1, since no must-pass row
  carries this type.", which he kept by his click of 2026-11-02 (reading O-R4).

  **What did not change.** No selector key, form, field, matcher or enum, so the
  generated schema is untouched. No doctrine, spec, schema, policy, runtime,
  synthetic or corpus file. No scored matcher and no precision or recall claim:
  the `ontology-matchers` entry stays STUB, and whether it moves is his
  decision (reading O-R6). No hook command, CI step or gate command changed. No
  connector's conformance is claimed, since the mode reads the repository's
  corpora and no connector's events (reading O-R5). PSE has no tag.

  **Validation.** The kernel gate on the staged tree of 2026-11-02 read 25
  implemented, 0 failed, 4 unratified and refusing, 1 stubbed, 2 pending; the
  rest is in the worklog entry of 2026-11-08.

- **2026-11-02. The since-last-record extraction's three misreads corrected.**

  **What changed.** `tools/since_last_record.py` reads a click the app
  delivered as its button's label as that click (marked "by its label"), lists
  the harness's own records in the user role, a context-compaction summary or a
  notice such as a classifier stop, by stamp and kind instead of marking them
  typed, and prints each stamp with the local offset in force at that instant,
  written after it, instead of the offset of the day it runs. A typed line
  equal to a label of the latest wrap-up call reads the same as such a click,
  which the mark and the docstring now say. Its self-test plants the new cases
  and checks two stamps on either side of a daylight-time change against the
  operating system's clock, read independently of the conversion, with the
  fixed-offset conversion seen to differ where the zone observes daylight
  time, and plants a record typed in two text blocks, because the verifier's
  re-check found the first draft misfiling a second block as a harness record:
  21 checks, 15 planted lines, 4 controls refusing. `AGENTS.md` section 8's description of the tool follows
  the change. Over the 2026-10-28 session's transcript the tool now reads that
  day's nine clicks as clicks and lists seven harness records.

  **Which surfaces moved.** `tools/since_last_record.py`, `AGENTS.md` section
  8, the worklog and its archive, the handoff.

  **What validation ran.** The tool's self-test; the tool over the 2026-10-28
  transcript; a Sonnet 5.5 verifier's two reads of the staged change, with
  three controls seen failing on a copy and one defect found and closed; hygiene and its self-test, the repo scan, the kernel gate, the
  pre-commit hook and both diff checks on the staged tree.

  **What did not change.** No doctrine, spec, schema, policy, ontology,
  synthetic, generated or corpus file; no gate, battery or CI step, because
  the extraction is a records aid that joins no gate, as the 2026-10-25 entry
  says. Nothing about who may be a subject, what may be retained or what may
  leave.

- **2026-10-28. Step 9, Step 12's schema and harness, Step 10 drafted, the
  Sherlock connector on cassettes, and the application's first slice.**

  **What changed.** `spec/divergence-register.yaml` exists with 30 entries and
  `tools/validate_divergence_register.py` derives the required entry list from
  a JSON-pointer diff of the PSE schema and `zmeta-event-1.0`, so the register
  cannot go stale silently; `tools/render_divergence_register.py` writes the
  Markdown rendering and refuses when it drifts. `schema/connector-manifest.schema.json`
  and `tools/validate_manifest.py` define and check what a connector may
  declare, with `conformance/connector-harness/fixture.schema.json` for its
  fixtures. `runner/subject_guard.py` drafts Step 10: `evaluate()` runs SS-8's
  order with the NEVER list first, reads every value from the compiled policy,
  and refuses every request while the pin of record carries no dated row for
  the SS-14 item 6 artifacts; `tools/validate_authorization.py --dispatch-paths`
  reads every Python file under `runner/`, `connectors/` and `app/` for a site
  that runs a process, opens a connection or constructs argv and refuses while
  `runner/dispatch_allowlist.yaml` is absent. `connectors/sherlock/` is the
  first connector, on hand-built cassettes with placeholders only, and
  `tools/validate_connector_conformance.py` is rung 4 of the ladder. `app/` is
  the application's first slice: the SQLite store with the Postgres DDL as its
  record, the ingest door through `tools/validate.py`, rebuild and replay, a
  loopback-only server with an egress guard, the case-scoped social web view,
  the Lineage Drawer, PATHS, DOSSIER and the SSE stream, with amendments 9.1 to
  9.15 appended to `docs/PLAINSIGHT-design.md`. On the maintainer's instruction
  of the same day (his click at 12:09 on the offered action labelled "Build
  them now"), three more pieces: an emit of a platform-bound selector may declare
  `platform_from_item` on an endpoint-unit connector, the shape the design's
  section 6.2 draws (MF-R17), which the Sherlock manifest uses with a platform
  token derived from the site name (SH-R18); `policy/retention.yaml` line 870
  reads `present: true` for the `canary_subject_class` part the tree now
  requires and declares, with the retention self-test's mutation flipping the
  flag rather than setting it; and the application's tests join the kernel
  gate, `make test` and CI (APP-R30), with a scanner rule that a patch target
  in a test module is not a dispatch site (VA-R6) and the allowlist draft
  re-measured at four sites (DA-R2, outside the tree). Every reading an agent
  took is recorded in the artifact that carries it (DR, MF, PIN-R9, APP, SG,
  VA, DA, SH, CC) and awaits the maintainer. Built under his typed release of
  2026-10-28 01:47 by six adversarially reviewed Workflow runs; the worklog
  entry of the same date carries the counts.

  **Which surfaces moved.** `spec/`, `schema/`, `conformance/connector-harness/`,
  `runner/`, `connectors/`, `app/`, eight files under `tools/`, the Makefile,
  the hook, CI (which now clones the public `zmeta-spec` at v1.1.27, installs
  pytest and runs the guard, adapter and application tests), `.gitattributes`
  (cassette bytes), `policy/retention.yaml` (one line, 870), `AGENTS.md`
  section 5, `CONFORMANCE.md` sections 1 to 4, `README.md` (one sentence on
  RT-15's parts), `docs/PLAINSIGHT-design.md` section 9 (appended), this file,
  the worklog and its archive, and the handoff.

  **What validation ran.** Each run's builder, fixer and verifier ran its
  battery one command at a time with every negative control seen failing; on
  the staged tree, the whole battery once more by the session: every validator
  and self-test, the repo scan (148 tracked files, no filled selector), the
  guard, adapter and application suites (22, 51 and 195 passed, 1 skipped, 91
  paired controls), the pre-commit hook, both diff checks, and the kernel gate
  at 32 entries: 24 implemented and passing, 4 unratified and refusing, 2
  stubbed, 2 pending. `--dispatch-paths` refuses by design while the allowlist
  is absent, with four sites outside the gate (two subprocess calls in the
  ingest door, the loopback listener, the operator-gated docker test), all in
  DA-R2.

  **What did not change.** No doctrine file, stamp, ontology entry, synthetic
  file, generated schema or policy file, or corpus row; in `policy/` one word
  on one line, on the maintainer's instruction. No allowlist was created: DA-R2
  is a draft outside the tree. No connector, adapter or runner ran against a
  platform, and no cassette carries a filled value. Nothing was committed or
  pushed by the session.

- **2026-10-25. The since-last-record extraction joins the closeout rule.**

  **What changed.** `AGENTS.md` section 8 gains a dated amendment: before the
  records are written, a closeout runs `tools/since_last_record.py` from the
  stamp of the session's last record to the end of its own transcript and files
  the output beside the closeout record, outside the tree; the session reads it
  before writing any message of the maintainer's into a record, and a line the
  tool marks as a click on an offered action or a selection on an offered
  question is never written as typed. The tool is new. It classifies the
  maintainer's lines by how they arrived (typed; a click, detected by comparing
  the text with the actions offered in the most recent wrap-up call before it,
  a message the app cut at 300 characters included; a selection, read from an
  AskUserQuestion answer), lists every message sent and received verbatim, and
  the last assistant texts. It refuses a since without a zone and an output
  path inside the repository, and exits 2 on a file that is not a transcript.
  Its `--self-test` plants one line of each kind and asserts the
  classification, keeps a line equal to a superseded or a later offer typed,
  and sees four controls refuse: a since past the last entry returns zero
  entries, a file that is not a transcript exits 2, a since without a zone and
  a path inside the repository are refused. The Makefile target
  `since-last-record` runs the self-test, because the hygiene gate refuses a
  tool no target runs; by the drafting session's decision, put to the
  maintainer, it is not in `preflight`. It was decided on
  the maintainer's selection of the offered option in the PLAINSIGHT session on
  2026-10-25, after the parent folder's spin-up protocol of 2026-10-24; the tool
  is a copy under this repository's process, not an import, adapted after the
  playbook's click test was found never to fire here, because it looked for an
  attachment this harness does not write.

  **Which surfaces moved.** `AGENTS.md` section 8, `tools/since_last_record.py`,
  the Makefile, this file, the worklog and its archive, and the handoff.

  **What validation ran.** The tool's self-test, fourteen checks with four
  controls seen refusing; all sixteen preflight commands; both forms of
  `git diff --check`; the kernel gate exited 0 (16 passed, 3 unratified and
  refusing, 2 stubbed, 5 pending).

  **What did not change.** No doctrine file, stamp, schema, policy value,
  ontology entry, corpus row, hook line, `preflight` line or CI step; the
  extraction is not a gate and joins no battery.

- **2026-10-02, morning. The fourth review's open findings and the fifth
  review's.**

  **What changed.** A typed placeholder must be a token the cast's truth file
  carries. The register is read as GitHub renders its table, and a row with no
  fixture name refuses. A refusal prints a key, a pending id, a register cell or
  a fixture value only when a vocabulary the gate reads holds it, and the
  self-test fails a break whose refusal prints a word it planted. The phone shape
  reads every Unicode dash and the minus sign. An empty selector registry
  refuses rather than switching its check off. RT-15's clause measure removes
  tilde fences and a comment or fence left open, and reads a withdrawal anywhere
  in its section; the hook measure reads the hook as the shell does. A pair's
  value is read inside a mapping, as a key, in a set and without its padding. A
  rule is written as a boolean, a 0 or 1 is a leaf, and the cadence's steps are
  pinned by when and act. Five fourth-pass and ten fifth-pass findings, and
  fifteen sixth-pass findings, two of them in part and two of them regressions
  in this change's own first version. A seventh pass found six more
  regressions in the sixth pass's fixes, and those were backed out: the hook
  measure also requires the line test of `77fe6da`, and the earlier alias and
  phone forms are restored. Decided under the maintainer's words of
  2026-10-02 10:14 relayed by the parent session; stricter only, and
  revertible.

  **Which surfaces moved.** `tools/validate_authorization.py`,
  `tools/validate_retention.py`, `conformance/gate/README.md` section 5, the
  worklog and its archive, and the handoff.

  **What validation ran.** The two self-tests, 147 and 184 breaks; `--policy`,
  `--repo-scan`, `--shred-roundtrip` and `--fixtures` output byte-identical to
  the previous commit; all sixteen preflight commands; both forms of
  `git diff --check`. The kernel gate exited 0.

  **What did not change.** No policy value, corpus row, schema, doctrine file or
  stamp.

- **2026-10-01, afternoon. The fourth pass, and the checkpoint closeout.**

  **What changed.** The survivability and cadence pins name their item. YAML
  sequences build lazily, and a file only the safe reader can read refuses. A
  merged value overridden by a placeholder is kept. A record selector's shape,
  container and type are checked. Undeclared field names and malformed pending
  ids are not printed. The phone shape reads any space or dash. Every YAML 1.1
  boolean spelling is a rule leaf. Two new breaks cover the whole-node pins and
  the hash guard. Eight findings of a fourth adversarial pass, decided under the
  operator's grant of 2026-09-30 23:28 as resumed at 12:24 and confirmed for
  merges at 12:37, and revertible. Four confirmed findings stay open.

  **Which surfaces moved.** `tools/validate_retention.py`,
  `tools/validate_authorization.py`, the worklog and the handoff.

  **What validation ran.** The two self-tests, 163 and 129 breaks; `--policy`,
  `--repo-scan` and `--fixtures` output byte-identical to the previous commit;
  all sixteen preflight commands; both forms of `git diff --check`. The kernel
  gate exited 0.

  **What did not change.** No policy value, corpus row, schema, doctrine file or
  stamp.

- **2026-10-01, afternoon. A third pass over the authorization fixes and the
  records.**

  **What changed.** Every Finding masks an email or phone shape at
  construction, and the self-test fails any refusal that prints one.
  `SCHEMA_NODE_PINS` holds the two selector nodes whole, so `prefixItems`
  refuses. A record selector must be the contract's object, a selector value a
  typed placeholder, and the phone and address shapes read more forms. Two
  crashes are named refusals, and the register breaks go through the parser.
  Prose and comments are corrected in both tools. **This corrects the entry
  below for `9fad18e`**: seventeen findings were decided, not fourteen. Ten
  third-pass authorization findings and fifteen records findings, decided
  under the operator's grant of 2026-09-30 23:28 as resumed at 12:24 and
  confirmed for merges at 12:37, and revertible.

  **Which surfaces moved.** `tools/validate_authorization.py`,
  `tools/validate_retention.py` (comments and a docstring),
  `conformance/gate/README.md` section 5, the worklog and the handoff.

  **What validation ran.** The authorization self-test, 124 breaks, with the
  masking shown to be what the leak breaks need; `--fixtures` output
  byte-identical to the previous commit; all sixteen preflight commands; both
  forms of `git diff --check`. The kernel gate exited 0.

  **What did not change.** No corpus row, schema, policy value, doctrine file or
  stamp.

- **2026-10-01, afternoon. A third pass over the retention fixes.**

  **What changed.** The rule classification reads lists and string booleans,
  with nine more pins, among them the case narrative's `survives: false`. The
  YAML pair reader constructs self-referential anchors, flattens merge keys,
  reads tagged mappings, keeps repeats across case and nested lists, survives a
  sequence used as a key, and falls back to the safe loader; `53da6ce` had
  regressed on the first two. RT-15's clause and hook are measured by shape,
  RT-16's code entry is pinned whole, STRATA_ROWS and DURATIONS compare type,
  and a recursive policy is reported as malformed. **This corrects the entry
  below for `53da6ce`**, whose "every compiled boolean and stratum" skipped
  lists. Twelve findings of a third adversarial pass, decided under the
  operator's grant of 2026-09-30 23:28 as resumed at 12:24 and confirmed for
  merges at 12:37, and revertible.

  **Which surfaces moved.** `tools/validate_retention.py`, the worklog and the
  handoff.

  **What validation ran.** The retention self-test, 155 breaks; `--policy` and
  `--repo-scan` output byte-identical to the previous commit; all sixteen
  preflight commands; both forms of `git diff --check`. The kernel gate exited
  0.

  **What did not change.** No policy value, doctrine file or stamp.

- **2026-10-01, afternoon. The second review's authorization findings.**

  **What changed.** A-12 catches a reference copied from its baseline, a field
  copy on one side only, a type change and an empty key. A-17 refuses a
  criterion no dated row covers. `SCHEMA_PINS` holds the types, references and
  closure. A-08 reads the raw string, keys, grouped phones and numbers. A-13
  refuses a repeated register row (`AUTH_REGISTER_NAME_DUPLICATE`). A-01 masks a
  shaped key rather than quoting it. Fourteen findings of the second
  adversarial pass, decided under the operator's grant of 2026-09-30 23:28 as
  resumed at 12:24 and confirmed for merges at 12:37, and revertible.

  **Which surfaces moved.** `tools/validate_authorization.py`, the worklog and
  the handoff.

  **What validation ran.** The authorization self-test, 113 breaks; `--fixtures`
  output byte-identical to the previous commit; all sixteen preflight commands;
  both forms of `git diff --check`. The kernel gate exited 0.

  **What did not change.** No corpus row, schema, policy value, doctrine file or
  stamp.

- **2026-10-01, afternoon. Every compiled retention boolean and stratum is
  pinned or named, and the pair reader reads the forms people write.**

  **What changed.** Twenty-three more compiled rules are pinned. `UNPINNED_BY_NAME`
  names the twenty-eight that remain, and `--policy` refuses an unclassified
  one (`RETENTION_POLICY_RULE_UNCLASSIFIED`). The pair reader keeps scalars as
  strings, every value of a repeated key, list items and keys in any case, drops
  a UTF-8 byte-order mark, and reads a `.json` file of JSON lines. **This
  corrects the entry below for `78131d7`**: "the last nine unpinned rules" was
  false. Four findings of the second adversarial pass, decided under the
  operator's grant of 2026-09-30 23:28 as resumed at 12:24 and confirmed for
  merges at 12:37, and revertible.

  **Which surfaces moved.** `tools/validate_retention.py`, the worklog and the
  handoff.

  **What validation ran.** The retention self-test, 135 breaks; `--policy` and
  `--repo-scan` output byte-identical to the previous commit; all sixteen
  preflight commands; both forms of `git diff --check`. The kernel gate exited
  0.

  **What did not change.** No policy value, doctrine file or stamp.

- **2026-10-01, afternoon. The retention gate's enforcement checks are keyed and
  measured, after a second adversarial pass.**

  **What changed.** RT-15's table is compared with the tree by clause, four parts
  each once (`RT15_PART_CLAUSES`); RT-16's three entries are pinned by key
  (`RT16_ENFORCEMENT`, `RT16_CLAUSE_WRITTEN`); `rt15_parts` reads the section 4
  sentence, an uncommented hook command and parsed manifests, and measures an
  unreadable file as absent rather than crashing. RT-9 checks 2 and 3 are pinned
  in both artifacts, pins compare type, the pair walk survives a
  self-referential anchor, and two refusals name the right criterion. Nine
  findings of the second adversarial pass, decided under the operator's grant
  of 2026-09-30 23:28 as resumed at 12:24 and confirmed for merges at 12:37, and
  revertible.

  **Which surfaces moved.** `tools/validate_retention.py`, the worklog and the
  handoff.

  **What validation ran.** The retention self-test, 105 breaks and two measured
  cases; `--policy` and `--repo-scan` output byte-identical to the previous
  commit; all sixteen preflight commands; both forms of `git diff --check`. The
  kernel gate exited 0.

  **What did not change.** No policy value, fixture, doctrine file or stamp.

- **2026-10-01, afternoon. The retention policy's last nine unpinned rules are
  pinned.**

  **What changed.** `PINNED_RULES` adds the cassette rule's four fields, the
  permanent strata, the per-case data key, and the full-text index's stratum,
  per-case scope and sharing, each checked against RT-1, RT-2, RT-4 or RT-7.
  One finding of the Step 8 adversarial review, decided under the operator's
  overnight grant of 2026-09-30 23:28 as resumed at 12:24, and revertible.

  **Which surfaces moved.** `tools/validate_retention.py`, the worklog and the
  handoff.

  **What validation ran.** The retention self-test, 93 breaks; the nine flips
  run in memory against the previous tool, which refused none, and this one,
  which refuses all; `--policy` output byte-identical to the previous commit;
  all sixteen preflight commands; both forms of `git diff --check`. The kernel
  gate exited 0.

  **What did not change.** No policy value, doctrine file or stamp. Every change
  makes a gate stricter.

- **2026-10-01, afternoon. The generated policies stop naming an evaluator that
  does not exist.**

  **What changed.** `tools/generate_pse.py` wrote that the composed-chain rules
  are evaluated by `tools/validate_authorization.py` at Step 8, and
  `tools/validate.py`'s header said the same. No chain is evaluated. The
  generator's two sentences and the header now say that gate rows assert the
  rules, that the rows are held, and that the evaluator is VA-U1's, with
  `runner/subject_guard.py` at Step 10. `policy/lineage.yaml` and
  `policy/violation-codes.yaml` are regenerated. One finding of the Step 8
  adversarial review, decided under the operator's overnight grant of
  2026-09-30 23:28 as resumed at 12:24, and revertible.

  **Which surfaces moved.** `tools/generate_pse.py`, `policy/lineage.yaml`,
  `policy/violation-codes.yaml`, `tools/validate.py`, the worklog and the
  handoff.

  **What validation ran.** Both `--check` modes, with the schema, the semantics
  and producer-authority policies and both corpora byte-identical; all sixteen
  preflight commands; both forms of `git diff --check`. The kernel gate exited
  0.

  **What did not change.** No rule, code, fixture, layer-model entry, doctrine
  file or stamp.

- **2026-10-01, afternoon. A-08 finds an email or phone shape under any key.**

  **What changed.** A-08 read only the values of ten selector keys. A second pass
  now refuses an email or E.164 phone shape in any string of a gate corpus row,
  outside a bracketed placeholder, as `AUTH_VALUE_NOT_PLACEHOLDER`. One finding
  of the Step 8 adversarial review, decided under the operator's overnight grant
  of 2026-09-30 23:28 as resumed at 12:24, and revertible.

  **Which surfaces moved.** `tools/validate_authorization.py`, the worklog and
  the handoff.

  **What validation ran.** The authorization self-test, 86 breaks, with the
  second pass shown to be what refuses its two; `--fixtures` output
  byte-identical to the previous commit; all sixteen preflight commands; both
  forms of `git diff --check`. The kernel gate exited 0.

  **What did not change.** No corpus row, schema, policy value, doctrine file or
  stamp.

- **2026-10-01, afternoon. The authorization schema's bounds and refusing forms
  are pinned, and a string of spaces is blank.**

  **What changed.** `tools/validate_authorization.py` pins seventeen of the
  schema's bounds and refusing forms by value, among them `selector_type`'s
  empty enum (SAS-U1), `evidence_ref`'s refusal (SA-U2, SA-U11), `minItems` and
  `minimum`, and refuses a difference as `AUTH_SCHEMA_BOUND_DRIFT`. Purpose,
  authorized_by and the selector value require one character that is not white
  space, and SAS-R4's reading and cost sentence say what is true. Three findings
  of the Step 8 adversarial review, decided under the operator's overnight grant
  of 2026-09-30 23:28 as resumed at 12:24, and revertible.

  **Which surfaces moved.** `schema/subject-authorization.schema.json`,
  `tools/validate_authorization.py`, the worklog and the handoff.

  **What validation ran.** The authorization self-test, 84 breaks, with the pin
  check shown to be what refuses its seventeen; `--fixtures` output
  byte-identical to the previous commit; all sixteen preflight commands; both
  forms of `git diff --check`. The kernel gate exited 0.

  **What did not change.** No unratified entry is answered: the empty enum and
  the refusing `evidence_ref` stay as they were and are now held there. No
  policy value, corpus row, doctrine file or stamp.

- **2026-10-01, afternoon. Every retention enforcement entry states whether it
  exists, and the gate checks the statement.**

  **What changed.** `policy/retention.yaml` cites EG-5 for the crossing table
  and the disclosure export, marks RT-16's reconcile `present: false`, and notes
  that RT-10's columns carry no pinned connector version. `--policy` refuses an
  enforcement entry with no `present` flag
  (`RETENTION_POLICY_ENFORCEMENT_UNSTATED`), and RT-16's flag or any of RT-15's
  four flags that disagrees with the tool or the tree
  (`RETENTION_POLICY_ENFORCEMENT_MISSTATED`). Two findings of the Step 8
  adversarial review, decided under the operator's overnight grant of
  2026-09-30 23:28 as resumed at 12:24, and revertible.

  **Which surfaces moved.** `policy/retention.yaml`,
  `tools/validate_retention.py`, the worklog and its archive, and the handoff.

  **What validation ran.** The retention self-test, 84 breaks, with the new
  checks shown to be what refuses their three; `--policy` output byte-identical
  to the previous commit; all sixteen preflight commands; both forms of `git
  diff --check`. The kernel gate exited 0.

  **What did not change.** No compiled rule, duration, unratified entry,
  doctrine file or stamp. U-08's question is unchanged; the gap goes to the
  operator as a queue item.

- **2026-10-01, overnight. The gate register is reconciled column by column.**

  **What changed.** A-13 read only the name column of the register in
  `conformance/gate/README.md` section 4. It now reads each row's criterion,
  decision, step, basis, code and hold against its fixture, on the register's
  notation, and refuses a contradiction as `AUTH_REGISTER_ROW_DRIFT`. Four
  shortened Criterion cells now carry the fixture's field whole, and the README
  states the notation. One finding of the Step 8 adversarial review, decided
  under the operator's overnight grant of 2026-09-30 23:28, and revertible.

  **Which surfaces moved.** `tools/validate_authorization.py`,
  `conformance/gate/README.md` section 4, the worklog and the handoff.

  **What validation ran.** The authorization self-test, 67 breaks, with the
  column check shown to be what refuses its four; `--fixtures` output
  byte-identical to the previous commit; all sixteen preflight commands; both
  forms of `git diff --check`. The kernel gate exited 0.

  **What did not change.** No corpus row, policy value, schema, doctrine file or
  stamp.

- **2026-10-01, overnight. The repo scan reads a selector written as a type
  beside a value.**

  **What changed.** RT-15's scan matched the typed string form only. It now
  pairs `selector_type` with `value`, and `target_selector_type` with
  `target_selector`, within one mapping in JSON lines, .json files and .yaml
  files, reads a mapping key that names a shape-detectable type, and matches a
  typed domain in any case. Its notice names the forms it still does not reach,
  and its summary reports the pairs read. One finding of the Step 8 adversarial
  review, decided under the operator's overnight grant of 2026-09-30 23:28, and
  revertible.

  **Which surfaces moved.** `tools/validate_retention.py`,
  `tools/validate_conformance.py`, `AGENTS.md` section 5, `CONFORMANCE.md`
  section 4, the worklog and the handoff.

  **What validation ran.** The retention self-test, 81 breaks, with the new code
  shown to be what refuses its three; the scan over the tree, clean across 482
  pairs; all sixteen preflight commands; both forms of `git diff --check`. The
  kernel gate exited 0.

  **What did not change.** No registry entry, policy value, doctrine file or
  stamp, and no allowlist: a pair is compared with the allowlist in its typed
  form, as the typed pass is, so the sealed cast's question stays plainsight-6.

- **2026-10-01, overnight. A-19 runs through the pin reader.**

  **What changed.** A-19, the check Step 8's done-condition names, built every
  case from a fixture-supplied stamp list and never called the reader. It now
  also runs on three in-memory copies of the pin of record, short a criterion,
  short an artifact, and complete, so a reader that stamps everything or nothing
  is refused. One finding of the Step 8 adversarial review, decided under the
  operator's overnight grant of 2026-09-30 23:28, and revertible.

  **Which surfaces moved.** `tools/validate_authorization.py`, the worklog and
  the handoff.

  **What validation ran.** The authorization self-test, 63 breaks, with the new
  block shown to be what refuses its three; `--fixtures` output byte-identical
  to the previous commit; all sixteen preflight commands; both forms of `git
  diff --check`. The kernel gate exited 0.

  **What did not change.** No corpus row, policy value, schema, doctrine file or
  stamp.

- **2026-10-01, overnight. SS-5's one-field check compares every gate input.**

  **What changed.** A-12 compared an SS-5 fixture with its baseline on the
  authorization record alone. It now compares the record, the chain, the
  dispatch, the given inputs and the instant, pairing each row's identifiers one
  to one, and requires a chain copy of the field to agree with its record. The
  pivot-depth fixture's item locator, which differed from its baseline's, is
  restored. Three findings of the Step 8 adversarial review, decided under the
  operator's overnight grant of 2026-09-30 23:28, and revertible.

  **Which surfaces moved.** `tools/validate_authorization.py`,
  `conformance/gate/decisions.jsonl`, the worklog and the handoff.

  **What validation ran.** The authorization self-test, 60 breaks, with the
  pairing check shown to be what refuses its break; `--fixtures` output
  byte-identical to the previous commit; all sixteen preflight commands; both
  forms of `git diff --check`. The kernel gate exited 0.

  **What did not change.** No policy value, schema, doctrine file or stamp, and
  no row's assertion.

- **2026-10-01, overnight. RT-15's enforcement is stated as two of four parts,
  measured on every scan.**

  **What changed.** The repository said three of RT-15's four enforcement parts
  were in place, counting git history as the fourth, which RT-15 does not list.
  Two are: the AGENTS.md clause and the scan in the hook. The scan now measures
  the four parts on every run and names the two missing, and its self-test fails
  if the measure disagrees with the policy's enforcement table. One finding of
  the Step 8 adversarial review, decided under the operator's overnight grant of
  2026-09-30 23:28, and revertible.

  **Which surfaces moved.** `tools/validate_retention.py`,
  `tools/validate_conformance.py`, `AGENTS.md` section 5, `README.md`,
  `CONFORMANCE.md` section 4, the worklog and the handoff.

  **What validation ran.** The retention self-test with the new cross-check;
  the scan's notice read; all sixteen preflight commands; both forms of `git
  diff --check`. The kernel gate exited 0.

  **What did not change.** No check, refusal, policy value, doctrine file or
  stamp.

- **2026-10-01, overnight. Thirteen compiled retention rules and RT-9's guards
  are pinned by value, and item 6 reads RETENTION.md per criterion.**

  **What changed.** `PINNED_RULES` pins thirteen rules from RT-3 to RT-19
  (`RETENTION_POLICY_RULE_DRIFT`). RT-9's check 1, its required failures, the
  witness's place, and checks 4 and 5 are pinned by value in both artifacts,
  where they were substring tests, and the fixture's shred step must spare the
  canary. The authorization gate checks RT-1 to RT-19 per criterion for SS-14
  item 6. Three findings of the Step 8 adversarial review, decided under the
  operator's overnight grant of 2026-09-30 23:28, and revertible.

  **Which surfaces moved.** `tools/validate_retention.py`,
  `tools/validate_authorization.py`, their self-tests, the worklog and the
  handoff.

  **What validation ran.** The retention self-test, 77 breaks; the
  authorization self-test, 56; every mode refusing exactly as before; all
  sixteen preflight commands; both forms of `git diff --check`. The kernel gate
  exited 0.

  **What did not change.** No policy value, fixture value, doctrine file or
  stamp. Every change makes a gate stricter.

- **2026-10-01, overnight. The RT-11 halt is pinned by value, and the repo scan
  reads UTF-16 and refuses binary bytes.**

  **What changed.** R-18 compares the halt block and the ledger's halt acts
  with `HALT_PIN` by value, where it matched substrings. The repo scan decodes
  a file by its UTF-16 or UTF-32 byte-order mark, refuses NUL-bearing bytes
  without one as `RETENTION_REPO_SCAN_SOURCE_UNREADABLE`, and names compressed
  and binary containers as not read. A clean combined `--policy
  --shred-roundtrip` run reports both modes. From the Step 8 review's
  completeness critic, decided under the operator's overnight grant of
  2026-09-30 23:28, and revertible.

  **Which surfaces moved.** `tools/validate_retention.py` and its self-test,
  the worklog and the handoff.

  **What validation ran.** The retention self-test, 58 breaks and two decode
  cases; every retention mode refusing exactly as before; all sixteen preflight
  commands; both forms of `git diff --check`. The kernel gate exited 0.

  **What did not change.** No policy value, doctrine file or stamp. Every change
  makes the gate stricter.

- **2026-10-01, overnight. SS-14 item 7 counts the cast only when it is sealed,
  hash-verified and carries a confuser pair.**

  **What changed.** The authorization gate reads `tools/validate_cast.py`'s own
  seal, hash and confuser checks before it counts `synthetic/CAST.md` as met on
  the live pin, and the constructed check `AUTH_CAST_SEAL_UNREAD` refuses if that
  condition is removed while the cast is unsealed. From the Step 8 review's
  completeness critic, decided under the operator's overnight grant of
  2026-09-30 23:28, and revertible.

  **Which surfaces moved.** `tools/validate_authorization.py`, the worklog and
  the handoff.

  **What validation ran.** The authorization self-test and `--fixtures`, both
  unchanged on the real tree and both refusing with the condition removed in a
  scratch copy; all sixteen preflight commands; both forms of `git diff
  --check`. The kernel gate exited 0.

  **What did not change.** No policy, corpus row, cast file, doctrine file or
  stamp. A fixture-supplied stamp state is read as before, pending GF-U1.

- **2026-10-01, overnight. The pin-of-record reader reads the stamp wording as
  a closed grammar and binds a criterion only inside a stated range.**

  **What changed.** The whole-artifact Item cell is exactly "<what>, whole
  artifact" or a doctrine range "<NS>-1 to <NS>-<n>, all criteria"; a substring
  test let a row saying "not the whole artifact", or a struck or withdrawn row,
  stamp the whole file. A struck or withdrawn row stamps nothing. A criterion
  binds only inside a stated range or a row that names it. The 19xx or 20xx
  year bound is restored, and PIN-R6 states its limit. From the Step 8 review's
  completeness critic, decided under the operator's overnight grant of
  2026-09-30 23:28, and revertible.

  **Which surfaces moved.** `tools/pin_of_record.py`, the retention self-test,
  `AGENTS.md` section 7, the worklog and the handoff.

  **What validation ran.** The reader's self-test, 31 cases; the retention
  self-test, 53 breaks; the real pin binding the same five files and 58
  criteria; all sixteen preflight commands on the staged tree; both forms of
  `git diff --check`. The kernel gate exited 0.

  **What did not change.** No doctrine file, stamp, policy, schema or corpus.
  Every change makes the reader stricter.

- **2026-10-01, overnight. The authorization gate checks the whole row contract
  and pins its preflight and section stamps; the repo scan tests every match.**

  **What changed.** Every corpus row's decision and input keys are checked
  (`AUTH_DECISION_KEYS_UNEXPECTED`, `AUTH_GIVEN_KEYS_UNEXPECTED`) and a claimed
  collected string refuses (`AUTH_PAYLOAD_STRING_CLAIMED`). SS-5's fixtures must
  name SS-5 and the field and carry a record. A-18's second pass reads a row with
  no stamp state against the live pin. The contract's stamping sections and the
  four preflight checks are pinned in the tool (`RATIFY_SECTIONS`,
  `AUTH_PREFLIGHT_LIST_DRIFT`). The repo scan tests every match on a line. From
  the Step 8 review and its completeness critic, decided under the operator's
  overnight grant of 2026-09-30 23:28, and revertible.

  **Which surfaces moved.** `tools/validate_authorization.py`,
  `tools/validate_retention.py`, their self-tests, the worklog and the handoff.

  **What validation ran.** The authorization self-test, 55 breaks; the
  retention self-test, 52; `--fixtures` refusing exactly as before; all sixteen
  preflight commands on the staged tree; both forms of `git diff --check`. The
  kernel gate exited 0.

  **What did not change.** No policy, schema, corpus row, doctrine file or stamp.
  Every change makes a gate stricter.

- **2026-10-01, overnight. The retention gate pins RT-1's rows, its criteria and
  three non-numeric rules, and watches its own unratified refusal fire.**

  **What changed.** Each RT-1 strata row is pinned by name
  (`RETENTION_POLICY_STRATA_ROW_DRIFT`); R-01 refuses a subject value in any
  stratum outside the shred boundary, strata 4 and T included; the extension
  and ceiling rules are pinned beside the durations; the criteria check runs
  over RT-1 to RT-19 pinned in the tool (`RETENTION_CRITERIA_LIST_DRIFT`); and
  two self-test cases observe the unratified refusals fire. The halt check
  added earlier the same night as R-10 is R-18, because R-10 was taken. Five
  findings of the Step 8 adversarial review, decided under the operator's
  overnight grant of 2026-09-30 23:28, and revertible.

  **Which surfaces moved.** `tools/validate_retention.py` and its self-test, the
  worklog and the handoff.

  **What validation ran.** The retention self-test, 51 breaks; both retention
  modes refusing exactly as before; all sixteen preflight commands on the staged
  tree; both forms of `git diff --check`. The kernel gate exited 0.

  **What did not change.** No policy value, duration, stratum, doctrine file or
  stamp. Every change makes the gate stricter.

- **2026-10-01, overnight. The authorization gate compares five things it used
  to read and leave alone.**

  **What changed.** The schema's record shape against SS-4's nine fields
  (`AUTH_SCHEMA_RECORD_SHAPE_DRIFT`); SS-14 item 6's paths, not only its counts
  (`AUTH_RATIFY_LIST_DRIFT`); the compiled criteria against the ones
  `doctrine/SUBJECT_SELECTION.md` defines (`AUTH_CRITERION_NOT_COMPILED`); a
  row's render against the sentence compiled for its own value (A-07); and every
  decided row's assertion against its stamp state, not only the item 6 rows
  (A-18). Five findings of the Step 8 adversarial review, decided under the
  operator's overnight grant of 2026-09-30 23:28, and revertible.

  **Which surfaces moved.** `tools/validate_authorization.py` and its self-test,
  the worklog and the handoff.

  **What validation ran.** The authorization self-test, 47 breaks, six of them
  new; `--fixtures` refusing exactly as before; all sixteen preflight commands
  on the staged tree; both forms of `git diff --check`. The kernel gate exited
  0.

  **What did not change.** No policy, schema, corpus row, doctrine file or
  stamp. Every change makes the gate stricter.

- **2026-10-01, overnight. The Step 8 artifacts say what their tools do.**

  **What changed.** Seventeen findings of the Step 8 adversarial review:
  statements in the shred fixture, the gate README and corpus descriptions, both
  compiled policies, the authorization schema and three validators that were
  false when the tools run, mostly written before the tools were finished. The
  policy's N0 and L0 definitions are restored to doctrine's wording. Decided
  under the operator's overnight grant of 2026-09-30 23:28, and revertible.

  **Which surfaces moved.** `conformance/gate/README.md`,
  `conformance/gate/decisions.jsonl` (three description strings),
  `conformance/retention/shred-roundtrip.yaml`, `policy/retention.yaml`,
  `policy/subject-authorization.yaml`, `schema/subject-authorization.schema.json`
  (two descriptions), docstrings and help text in
  `tools/validate_authorization.py`, `tools/validate_retention.py` and
  `tools/validate_cast.py`, the worklog and the handoff.

  **What validation ran.** Each edited gate re-run to confirm it refuses exactly
  what it refused before; the parsed N0 and L0 definitions compared with
  doctrine's; all sixteen preflight commands on the staged tree; both forms of
  `git diff --check`. The kernel gate exited 0.

  **What did not change.** No check, value, duration, stratum, row assertion,
  pending list, unratified entry or refusal. No doctrine file, and no generated
  artifact.

- **2026-10-01, overnight. The repo scan reads every file, and a malformed or
  unreadable input refuses rather than passing or crashing.**

  **What changed.** Both repo-scan modes read names NUL-separated and decode
  every file with replacement, so a non-ASCII path or a non-UTF-8 file is no
  longer skipped, and an unshowable staged file refuses. The retention policy
  check refuses when the layer model's strata cannot be read, where it used to
  fall back to empty sets and pass RT-2's own refusal. A malformed policy or
  fixture refuses as `RETENTION_INPUT_MALFORMED` and a non-UTF-8 authorization
  input as `AUTH_INPUT_UNPARSEABLE`, both with exit 2, where each ended in a
  traceback. Five findings of the Step 8 adversarial review, decided under the
  operator's overnight grant of 2026-09-30 23:28, and revertible.

  **Which surfaces moved.** `tools/validate_retention.py` and its self-test,
  `tools/validate_authorization.py`, the worklog and the handoff.

  **What validation ran.** The retention self-test, 43 breaks; a planted handle
  in a non-ASCII-named and a non-UTF-8 file in a scratch repository, found by
  both modes; a malformed policy and a non-UTF-8 pin, each exit 2; all sixteen
  preflight commands on the staged tree; both forms of `git diff --check`. The
  kernel gate exited 0.

  **What did not change.** No doctrine file, stamp, policy, schema, corpus, or
  scan shape. Every change makes a gate stricter.

- **2026-10-01, overnight. RT-11's halt override refuses as U-17, the halt is
  graded, and no mode is dropped from a combined call.**

  **What changed.** `policy/retention.yaml` compiled an RT-11 halt override as
  permitted against the pin of record's RT-11 row, which reads "No override".
  `halt.override` and the ledger's `halt_override` act now defer to U-17, a
  class F entry the operator decides, and `tools/validate_retention.py` grades
  the halt as R-10 with three new self-test breaks. `--policy
  --shred-roundtrip` runs both modes, where it used to drop `--policy`, and
  every other combination of modes in the retention and authorization tools
  refuses rather than dropping one. Decided under the operator's overnight grant
  of 2026-09-30 23:28, and revertible.

  **Which surfaces moved.** `policy/retention.yaml`, `tools/validate_retention.py`,
  `tools/validate_authorization.py`, the worklog and the handoff.

  **What validation ran.** The retention self-test, 39 breaks; every mode
  combination by hand; all sixteen preflight commands on the staged tree; both
  forms of `git diff --check`. The kernel gate exited 0.

  **What did not change.** No doctrine file, stamp, schema or corpus. The
  question U-17 records is not decided: every option needs a doctrine or pin
  amendment, which is the operator's.

- **2026-10-01, overnight. One reader of the pin of record for every gate, and
  a self-test for it and for the doctrine gate.**

  **What changed.** The Step 8 adversarial review found that the doctrine,
  authorization and retention gates read `doctrine/DOCTRINE_STATUS.md` three
  ways, and that one dated row naming a path stamped the whole file.
  `tools/pin_of_record.py` is the one reader they now import, taking the
  stricter reading on every axis. A whole-artifact stamp needs an Item cell
  saying "whole artifact" or "all criteria" and a File cell naming the path
  alone; the Conclusion stamped cell must be a calendar date and nothing else;
  the ratifier must be declared; a stamp for an absent file stamps nothing;
  the contract is stamped by its sections 5 and 12; criterion rows come from the
  per-criterion table alone. Refusals state why a path is unstamped and quote
  the row format. `tools/validate_doctrine.py` gains a self-test, and the
  reader's self-test and the doctrine self-test join the hook, preflight, the
  kernel gate and CI. Decided under the operator's overnight grant of
  2026-09-30 23:28, and revertible.

  **Which surfaces moved.** `tools/pin_of_record.py`, new;
  `tools/validate_authorization.py`, `tools/validate_retention.py` and its
  self-test, `tools/validate_doctrine.py`, `tools/validate_conformance.py`;
  `.githooks/pre-commit`, the Makefile, CI; `AGENTS.md` sections 5 and 7;
  `CONFORMANCE.md` section 4; the worklog and the handoff.

  **What validation ran.** The reader's self-test, 21 cases, with each of its
  eleven rules deleted in a scratch copy and the self-test failing every time;
  the doctrine self-test, ten planted defects; the retention self-test, 36
  breaks; all sixteen preflight commands on the staged tree; both forms of
  `git diff --check`. The kernel gate exited 0 with 16 implemented checks
  passing.

  **What did not change.** No doctrine file, stamp, policy, schema, corpus,
  fixture or generated artifact. No current outcome: the same artifacts refuse
  and the same doctrine files bind. Every change makes a gate stricter or
  leaves it as it was. The header heuristic that skips a row whose Item cell
  begins with "Item" is kept, because accepting such rows would widen what
  stamps, which is class F.

- **2026-10-01, overnight. Four validators record their runs the way HY-1
  says, and the first gate-telemetry review is recorded.**

  **What changed.** `tools/validate_layer_model.py` and `tools/validate_cast.py`
  wrote one refuse record per finding and no run record, so their refusal counts
  were per finding; both now write one run record and one detail record per
  finding. The authorization and cast self-tests record as
  `authorization-self-test` and `cast-self-test`, and
  `tools/validate_retention.py --repo-scan --staged` as
  `retention-repo-scan-staged`, so no gate name mixes a mode that refuses by
  design with one that passes. The review that found these, the first under
  HY-2, ran under the operator's overnight grant of 2026-09-30 23:28 and is
  recorded in the worklog per HY-4.

  **Which surfaces moved.** The four validators' telemetry calls, the worklog,
  and the handoff.

  **What validation ran.** Every changed recording path exercised and its
  records read; `tools/tests/test_gate_log.py`; all fourteen preflight commands
  on the staged tree; both forms of `git diff --check`. The kernel gate exited
  0.

  **What did not change.** No check, refusal, exit code, threshold, gate entry,
  doctrine file, policy, schema or corpus. Records already in the log are left
  as written.

- **2026-09-30, overnight. The two values the repo scan refused are replaced
  with placeholders, and the kernel gate exits 0.**

  **What changed.** `tools/validate_retention.py --repo-scan` refused two
  filled handle selectors that predate Step 8, which held the kernel gate and CI
  red on every push since `0e0c840`. The worked example in
  `docs/PLAINSIGHT-FOUNDATION.md` now reads in the registry's form,
  `handle:<platform>/<string>`, and the `value_in_a_form` fixture in
  `tools/validate_ontology.py` keeps its platform segment a placeholder, so the
  line carries no complete typed handle while the check it exercises still
  fires. This is the first of the three moves the scan's refusal names. It was
  taken under the operator's overnight grant of 2026-09-30 23:28, relayed by the
  parent-folder session, and is revertible. `README.md` also translates the old
  `../ZISR COP/` path that two dated doctrine citations keep.

  **Which surfaces moved.** `docs/PLAINSIGHT-FOUNDATION.md` line 87,
  `tools/validate_ontology.py`, `README.md`, `AGENTS.md` section 5,
  `CONFORMANCE.md` section 4, the worklog, its archive, and the handoff.

  **What validation ran.** All fourteen preflight commands on the staged tree,
  with the ontology self-test refusing the edited break by `ONT_VALUE_IN_FILE`
  alone, and both forms of `git diff --check`. The kernel gate exited 0 with 14
  implemented checks passing, 3 unratified and refusing, 2 stubbed and 5
  pending.

  **What did not change.** No doctrine file, stamp, schema, policy file,
  generated artifact, corpus, or registry entry. `ontology/selectors.yaml` is
  untouched and no `repo_scan.document_exemptions` row was added, so the scan's
  reach is what it was. Both values remain in git history, which RT-15's fourth
  part names and no commit-time check reaches.

- **2026-09-28. Every validator self-test runs on the hook, preflight, the
  kernel gate and CI; CI stops skipping the steps after a red one; and the two
  ontology stubs nothing called are declared as STUB.**

  **What changed.** Five of the six validator self-tests, layer-model,
  ontology, cast, authorization and retention, ran on no automated path, and
  hygiene's ran only inside one CI step. All six now run in
  `.githooks/pre-commit`, in `make preflight`, as IMPLEMENTED entries in
  `KERNEL_GATE`, and in CI, where the five gain a named step each, placed before
  the kernel gate so a broken self-test turns its own step red. Every CI gate
  step now carries `if: ${{ !cancelled() }}`: the kernel gate was red on the
  runs for `4e6abda`, `38c93cc`, `132eef0` and `4a5c788`, and on all four the
  hook step and the co-authorship trailer check were skipped. `KERNEL_GATE` also
  gains STUB entries for `tools/validate_ontology.py --matchers` and `--corpus`,
  which print DEFERRED and exit 0, and grows from sixteen entries to
  twenty-four. The authorization note and the docstring of
  `tools/validate_authorization.py` said six of the nine SS-14 item 6 paths
  carry no dated row where the tool prints seven, and now say seven.

  **A cast self-test defect the wiring would have turned into a refusal.** The
  plainsight session's review found that two of the cast self-test's mutations
  assumed the file is unsealed: setting `sealed` true changes nothing on a
  sealed file, and the placeholder scan skips one. Sealing the cast, which is
  the operator's next ratifying act, would therefore have made the self-test
  exit 1 and the new hook refuse the sealing commit. Each mutation now
  constructs its own seal state, and the self-test runs every mutation against
  a sealed copy as well, so a mutation that leans on the file's current state
  fails at once.

  **Which surfaces moved.** `.github/workflows/ci.yml`, `.githooks/pre-commit`,
  the Makefile's preflight target and its comment,
  `tools/validate_conformance.py`, the cast self-test in
  `tools/validate_cast.py`, one docstring line in
  `tools/validate_authorization.py`, `AGENTS.md` section 5, `CONFORMANCE.md`
  section 4, the worklog, its archive, and the handoff.

  **What validation ran.** Before any edit, all six self-tests exited 0. After
  the edit, two deliberate breaks were applied to the tree and to an export of
  `4a5c788`: the 2026-09-08 `dead_code` regression in the layer-model
  self-test, and the shred round-trip's no-canary check made unreachable. On
  `4a5c788` the hook and preflight stayed green over both. On this tree the
  hook, preflight, the kernel gate's entry line and a named CI step each went
  red, and every file was restored byte for byte. A really sealed copy of the
  cast makes the `4a5c788` cast self-test exit 1 and the fixed one exit 0, and
  reverting the fix fails the sealed-copy pass on today's unsealed file. A
  scratch copy with dated rows for the seven unstamped SS-14 item 6 paths and
  the two contract stamp-target rows resolved turns the authorization self-test
  red, because row 8 of `conformance/gate/decisions.jsonl` asserts the item 6
  refusal from the real pin; the commit that completes item 6 edits that row
  too. The other five stayed green. CI was replayed locally rather than run on
  GitHub, and the worklog entry states what that replay does not cover. The
  plainsight session reviewed the change, asked for three fixes, and
  re-reviewed the fixed tree with the verdict commit; the worklog entry records
  both reviews and what was applied after the second.

  **What did not change.** No doctrine file, stamp, allowlist, NEVER list,
  authorization file, schema, policy file, generated artifact, corpus or
  fixture. No validator's checks: the edits to validators are the cast
  self-test's two mutations and its second pass, and one docstring count. The
  kernel gate stays red on `retention-repo-scan`, for the disclosed reason, and
  exits 1 exactly as before. `--corpus` stays owed.

- **2026-09-11. Step 8's eight artifacts are drafted, UNRATIFIED, and refuse
  until stamped; the kernel gate grows to sixteen entries and turns red on a
  live retention scan; a decision register and a patch reconciliation record
  what this session found and did not settle.**

  Two commits landed before this closeout act, `38c93cc` and `ff016af`, each
  recorded below under its own hash because this session committed them before
  reaching the point in `AGENTS.md` section 8's order, the battery, then the
  records, then the commit, where this entry and the two below it are written.
  This commit carries the third act: Step 8, and the records for all three.

  **Step 8.** Eight artifacts, 9,342 lines, all drafted by subagents in this
  session and all UNRATIFIED, refusing until `doctrine/DOCTRINE_STATUS.md`
  carries a dated row for each: `policy/subject-authorization.yaml` (1,403
  lines), `policy/retention.yaml` (1,617), `schema/subject-authorization.schema.json`
  (393), `conformance/gate/decisions.jsonl` (21), `conformance/gate/README.md`
  (548), `conformance/retention/shred-roundtrip.yaml` (542),
  `tools/validate_authorization.py` (2,713), and `tools/validate_retention.py`
  (2,105). Both policy files are hand-authored; `tools/generate_pse.py` owns
  exactly five outputs and neither is among them, and each carries a header
  saying so. `tools/validate_retention.py` replaces the D-001 stub.

  **The kernel gate.** Sixteen entries. Eight are IMPLEMENTED:
  doctrine, hygiene, layer-model, cast, telemetry, retention-repo-scan, schema,
  and ontology. Three are UNRATIFIED: authorization, retention-policy, and
  retention-shred-roundtrip. Five are PENDING: authorization-dispatch-paths,
  authorization-disjointness, retention-finding, divergence-register, and
  connector-conformance. `retention-repo-scan` moves out of STUB; it enforces
  three of RT-15's four parts. The fourth part is the code RT-15 names,
  `FIXTURE_CONTAINS_LIVE_SELECTOR`, which is not in the wire vocabulary, and
  git history, which is out of reach of any commit-time check.

  The kernel gate is red on one check. `tools/validate_retention.py
  --repo-scan` refuses on two filled handle selectors that predate Step 8:
  line 87 of `docs/PLAINSIGHT-FOUNDATION.md`, introduced in `1abb354`, a
  worked example in a rank-7 record of intent, and line 894 of
  `tools/validate_ontology.py`, introduced in `f4e00e1`, a designed value in
  that validator's own negative fixture. Neither value is reproduced here,
  because AGENTS.md section 4 refuses a selector value in a tracked file and
  the scan reads this file too. Both are true on shape and false in
  substance. `docs/PLAINSIGHT-design.md` and `docs/THE-GAMEPLAN.md` already
  carry `repo_scan.document_exemptions` rows of exactly this kind;
  `docs/PLAINSIGHT-FOUNDATION.md` does not. Adding those rows was proposed and
  refuted in this session: the proposal used a rank-1 citation above its lane,
  and narrowing an RT-15 scan is a reach decision. It is the operator's, and it
  is open. The pre-commit hook is unaffected, because it runs the same mode
  over the index rather than the working tree, and neither file this commit
  stages carries a selector.

  **CI fails on this commit when it is pushed.** Line 57 of
  `.github/workflows/ci.yml` runs `python tools/validate_conformance.py
  --kernel-gate`, which exits 1 while the scan refuses. The workflow goes red on
  the push and stays red until the operator decides the exemption. That is the
  gate reporting a true finding rather than a regression, and the alternative,
  leaving the scan a stub or pointing it at an empty index, would convert a true
  positive into a silent one.

  **Step 8 is not done.** `docs/THE-GAMEPLAN.md`'s done-when for Step 8 asks
  that `tools/validate_authorization.py --fixtures` and
  `tools/validate_retention.py --policy --shred-roundtrip` both be green,
  including the check that an unratified criterion refuses rather than
  permits. All three modes exit 1. Step 8 does not meet its own done-when.
  Every refusal is the designed one: `doctrine/DOCTRINE_STATUS.md` carries no
  dated row for any of the eight artifacts, so a criterion absent from the
  stamp table refuses, a missing artifact refuses, and a fully stamped state
  permits, the last two exercised by `--self-test`.

  **No review has run.** Step 8's artifacts have had no adversarial review.
  Compiling the decision register and finding the three defects below is
  drafting work, not a review of the artifacts against each other or against
  doctrine.

  **The decision register.** Sixty-six unratified placeholders in the
  artifacts were compiled and collapse to 51 distinct decisions, 15 entries
  being second or third copies. Twenty-two of the 51 are grounded in the
  stack's own documentation. Twenty-nine are the operator's, and 25 of those
  arrive with at least one option foreclosed. Eight lenses claimed 45 entries
  grounded and refuters overturned 15 of them, a 33 per cent over-report; every
  overturn ran one direction, a real rank-1 quote settling a neighbouring
  question, or two options eliminated and the survivor declared grounded. Four
  Fable refuters failed on exhausted usage credits and were re-run on Opus;
  before the re-run the same groups reported 31 grounded, and after it, 17. The
  register is at
  `Z-ISR/_session-artifacts/2026-09-11-plainsight-step8/DECISION_REGISTER.md`.

  **Defects found, not fixed.** Lines 137 to 139 of
  `tools/validate_conformance.py` say "six of the nine paths" where the tool
  prints seven refusals. The `evidence_ref` field in
  `schema/subject-authorization.schema.json` admits only the three pre-R4
  evidence kinds, which is what criteria SA-U2 and SA-U11 both land on.
  SA-U16's current `decided_at_step` placement is not wire-legal: line 607 of
  `spec/layer-model.yaml` requires that field on every REFUSED.

  **Patch 4b.** `patch-4b-obligation-drafts-CLASS-F.post-patch-3.patch` no
  longer applies; `git apply --check` exits 1 on `doctrine/DOCTRINE_STATUS.md`.
  The cause is a fifteen-minute race: the patch was regenerated at 2026-09-08
  18:40:19 and `4e6abda` was committed at 18:55:58, adding three rows to the
  table the patch anchors on. `git apply --3way` applies
  `CREDENTIAL_LIFECYCLE.md` and `EGRESS.md` cleanly and `DOCTRINE_STATUS.md`
  with conflicts; union-resolving that one table conflict yields 59 criteria.
  Line 192 of the handoff this commit replaces asserted the patch applies,
  which was false; the handoff no longer says it.

  **The push.** This session pushed `4e6abda` on the operator's instruction,
  `6247953..4e6abda`, then committed and pushed `38c93cc`; `origin/main` is at
  `38c93cc`. `ff016af` is one commit ahead of `origin/main`, and the operator
  has not instructed its push.

  Validation: doctrine at 58 criteria, hygiene and its self-test, layer-model
  and its self-test, ontology and its self-test, cast and its self-test, the
  validator's own self-test, `validate.py --kernel` at 44 must-pass events
  clean and 98 must-fail fixtures refused, `generate_pse.py --check`,
  `build_corpus.py --check`, the gate-log tests, both forms of `git diff
  --check`, and the pre-commit hook are all green. `tools/validate_conformance.py
  --kernel-gate` is red, on `retention-repo-scan` alone, for the reason above.
  The battery is not green end to end, and this entry does not describe it as
  such.

  **What did not change.** No doctrine file was edited and no criterion,
  conclusion, or stamp moved; `doctrine/DOCTRINE_STATUS.md` carries no new
  dated row. `runner/subject_guard.py` and `runner/dispatch_allowlist.yaml`,
  Step 10, are not built. The encrypted blob store, the sweep, and
  `verify_shred.py`, Step 11, are not built. No connector, no runner dispatch,
  no store. Nothing collected, no platform touched.

- **2026-09-11, `ff016af`. The moved sibling is repointed, the operator's
  local record is ignored, and CI's actions are pinned past Node 20's
  retirement.** *(Written in the closeout commit after, because this session
  committed the fix before the closeout act that records it.)*

  On 2026-09-10, between the previous closeout and this one, four producer
  repositories were consolidated into `../zisr-producers/`, so
  `../zisr-recon/` ceased to exist. PLAINSIGHT was not in scope of that move
  and did not move itself. Nineteen citations across eight files in this
  repository still named the old path; this commit repoints three of them,
  `README.md` and two pointers in `AGENTS.md`, to `../zisr-producers/recon/`,
  because those files describe the current tree in the present tense. The
  dated measurements in `doctrine/`, `docs/`, and the worklog archive keep the
  old path, because a record that states what was true when it was written is
  falsified by editing it after the fact. `tools/validate_hygiene.py` cannot
  see this class of breakage: its citation check, `PATH_REF_RE`, is anchored
  to in-repo prefixes and skips a sibling path by design, so a sibling
  citation that moves is structurally invisible to the battery, and that
  missing mechanism is not closed by this commit.

  `AGENTS.md` said the pre-commit hook runs six commands. It runs seven, which
  the Makefile's own comment above the preflight target already stated; this
  commit corrects the count.

  `LOCAL_*.md` is now in `.gitignore`. The account and provisioning checklist
  the operator keeps in that file carries mailbox addresses, account names,
  and hardware identifiers, which are operator identity rather than case
  material, and no existing rule covered them.

  CI's `actions/checkout` and `actions/setup-python` were pinned at `v4` and
  `v5`, both of which run on Node 20. GitHub removes Node 20 from its runners
  on 2026-09-16, after which those pins would stop the workflow rather than
  warn it. They are now the Node 24 majors, `v5` and `v6`.

  **What did not change.** No doctrine file, no criterion, no stamp. No
  schema, no policy file, no connector. Class A, B, and C by the commit's own
  accounting: nothing here alters who may be a subject, what may be collected,
  how long anything is held, or what may leave the machine.

- **2026-09-11, `38c93cc`. Every `fires_when` value in the layer model is
  quoted, and a code entry that carries none is refused.** *(Written in the
  closeout commit after, because this session committed the fix before the
  closeout act that records it.)*

  Seventeen of the fifty-seven `violation_codes.codes` entries in
  `spec/layer-model.yaml` were unquoted YAML flow mappings whose `fires_when`
  sentence contained a comma. YAML ends the value at that comma and turns the
  remainder into null-valued keys; the file still parsed, so no check saw the
  defect, and the generated `policy/violation-codes.yaml` documented those
  seventeen codes with half a sentence, the dropped half carrying the
  gate-fixture references Step 8 reads. This commit quotes all fifty-seven
  values, the seventeen truncated ones for meaning and the other forty so the
  file has one form rather than two, and regenerates
  `policy/violation-codes.yaml` from the corrected model; the diff measured
  25/17 in the policy file, 57/57 in the model, and 55/1 in
  `tools/validate_layer_model.py`, which gains check L-34, `CODE_ENTRY_KEYS`,
  refusing a code entry that carries a key outside the declared five or
  carries no `fires_when`.

  Two prior sessions recorded this fix as green while
  `tools/validate_layer_model.py --self-test` was exiting 1. The `dead_code`
  self-test fixture appended a code entry with no `fires_when`, which made
  L-34 fire alongside `LM_CODE_UNREFERENCED` and broke that row's
  `expect_only`. This commit gives the fixture a `fires_when` value; the
  self-test now reports 62 deliberate breaks, 62 refused, 50 by the expected
  code alone, 12 cascading, and 44 distinct codes exercised. No gate in the
  repository had run that self-test to catch the regression:
  `tools/validate_conformance.py` invokes the validator with `--quiet`, the
  pre-commit hook runs seven plain commands, `make preflight` runs eight, and
  `.github/workflows/ci.yml` runs one self-test, hygiene's. Only `make
  validate-layer-model` runs this one, and that is the hole that let two
  sessions call the fix green.

  Validation: `tools/generate_pse.py --check` and `tools/build_corpus.py
  --check` both confirm the schema, the other three policy files, and both
  conformance corpora are byte-identical, so the fix reaches only the files it
  targets.

  **What did not change.** No doctrine file, no criterion, no stamp. No
  schema, no connector. Class B and C by the commit's own accounting: no
  change to who may be a subject, what may be retained, or what may leave.

- **2026-09-08. Step 7 lands: the schema, the policy pack, the corpora and the
  contract, all generated from the layer model; the review's patches 2 and 3
  land in doctrine; the kernel gate grows to seven.**

  The operator decided three things on 2026-09-08 and this commit carries all
  three: the voice pass is parked, the 2026-09-03 review's patches 2, 3c and
  3b land, and Step 7 is built. It also carries what the repository going public
  the same day changed.

  **Doctrine.** Patches 2, 3c and 3b from
  `Z-ISR/_session-artifacts/2026-09-03-plainsight-doctrine-review-2/` land in
  five doctrine files, on the operator's instruction of 2026-09-08. Patch 2
  changes the domain `doctrine/SUBJECT_SELECTION.md` SS-4's required-field table
  gives `subject_class` from three classes to the seven R4 decided as maximum
  reach on 2026-08-26, and repairs SS-1's N0 paragraph the same way; that is a
  reach change in the table's text, Class F by effect, decided by the operator
  as R4 and instructed for landing here, and the commit is authored by the
  operator per R6 as amended. Patch 3c is patch 3 with its one pre-rewrite hash
  translated, twelve of thirteen hunks, ten confirmed minors including the
  `guard.py` precedent its own repository fixed; the thirteenth hunk was stale in
  intent and is dropped. Patch 3b is the sound HYGIENE.md hunk alone. Patch 4,
  the four Class F criteria, is regenerated against this tree as `patch-4b` in
  the review directory and is not applied; it waits on the operator.
  `doctrine/DOCTRINE_STATUS.md` gains two pending rows for the contract's
  sections 5 and 12 and one readings row for S7-R1 to S7-R7. No criterion's
  conclusion changed and nothing is stamped.

  **Step 7.** `tools/generate_pse.py` reads `spec/layer-model.yaml` and
  `ontology/selectors.yaml` and writes `schema/pse-event-0.1.schema.json`,
  `policy/semantics.yaml`, `policy/lineage.yaml`, `policy/producer-authority.yaml`
  and `policy/violation-codes.yaml`; `--check` regenerates them in memory and
  refuses drift. `tools/build_corpus.py` writes `conformance/must-pass.jsonl`,
  one synthetic case covering every subtype in one lineage chain, and
  `conformance/must-fail.jsonl`, one break per fixture, and refuses drift the same
  way. `tools/validate.py` is rung 2 of the conformance ladder: schema failures
  named through a code map, producer authority before any semantic check, the
  recursive denylist, the payload rules, lineage at subtype granularity, the
  cross-event citation and circularity rules, `expect_only`, no short-circuit,
  and a self-test that breaks the runner and asserts each break is caught.
  `spec/pse-semantics-contract.md` is written last, UNRATIFIED, thirteen
  sections with an enforcement label on every rule; its sections 5 and 12 are
  stamp targets. Seven readings the generator took where the model is silent are
  recorded as S7-R1 to S7-R7 in the contract, the schema and the semantics policy.
  The `schema` entry in `KERNEL_GATE` turns implemented, the pre-commit hook and
  `make preflight` gain the check, and `CONFORMANCE.md`, `docs/THE-GAMEPLAN.md`
  and the Makefile describe the new state.

  **The public repository.** Branch protection on `main` refuses force-pushes
  and deletions, requires linear history, includes admins, and sets no required
  status check; secret scanning and push protection are on; non-provider pattern
  scanning would not enable on this plan. The CI run on `6247953` passed every
  step, which the previous entry could not record. The handoff's claim that the
  2026-09-07 hash rewrite left the patch measurement intact is corrected: it
  moved one patch-3 anchor, which patch 3c fixes.

  Validation: the five validators with their self-tests, the twelve-case
  telemetry suite, `tools/validate.py --kernel` at 44 must-pass events clean and
  98 must-fail fixtures refused for the expected code with five self-test breaks
  caught, `git diff --cached --check`, the hook, and the kernel gate at 7
  implemented, 0 failed, 1 stubbed, 4 pending.

  **What did not change.** No criterion conclusion, no stamp, no basis. Patch 4
  is not applied and EG-7 does not exist in the tree. The layer model and the
  selector registry are unchanged in content. No voice edit is applied and the
  voice pass is parked by the operator's decision. The D-001 repo scan is still a
  stub. No connector, no runner, no store, no gate corpus. Nothing collected, no
  platform touched. The worklog moves its oldest entry to the archive without
  edit and gains this commit's entry.

- **2026-09-08. The pre-commit hook gains its executable bit, after the first
  CI run on GitHub found it unset.**

  `.githooks/pre-commit` had mode 100644 in every commit since Wave 0, and the
  bundle of the pre-rewrite history confirms the rewrite did not change it.
  Every verification that reported the hook executable, including the
  fresh-clone check of 2026-09-05, ran in Git Bash on Windows, where `test -x`
  reports true for any file with a shebang line. The defect stayed invisible
  until the publication commit reached GitHub and the CI step "Pre-commit hook
  is executable and runs" failed on Linux. This commit sets the mode to 100755,
  adds this entry, appends a postscript to the worklog entry for the
  publication commit, and rewrites the handoff to the state after the push; no
  other file changes.

  Validation: the local battery is unchanged, because a file mode does not
  affect a Windows checkout. The check that matters is the CI step on this
  commit, which runs after the push and cannot be recorded here.

  **What did not change.** No tooling content; the hook changes in mode only. No
  doctrine, no criterion, no stamp, no schema, no policy, no connector, no
  validator logic.

- **2026-09-07. The history is rewritten before the first push, and the
  public-facing files land.**

  The operator created a public repository at `github.com/JTC-byte/PLAINSIGHT`.
  Three things in the history were not publishable: the two earliest commits
  carried the example persona's real name and handles, which the entry below
  had replaced only at the tip; every commit carried the operator's personal
  email address as author and committer; and four documents carried absolute
  paths from the operator's machine. The whole history was rewritten with
  `git filter-repo` on a fresh clone before anything was pushed. The persona
  values were replaced in every historical blob by the map the entry below
  used, the address became the GitHub no-reply address for the account, and the
  paths became `<Z-ISR>` and `<wave-0-scratchpad>`. Nine commits in, nine out;
  the rewritten tip differs from the pre-rewrite tip in four files, path lines
  only; no rewritten commit contains the old values, the old address, or a
  machine path.

  Every hash changed. Current-state files cite the new hashes as of this
  commit: `AGENTS.md`, `CONFORMANCE.md`, `README.md`, `tools/validate_hygiene.py`,
  six doctrine files in their status lines, and the handoff. The worklog, its
  archive, and every entry below this one keep the hashes they were written
  with, and this table translates them.

  | Before | After |
  |---|---|
  | `5d53973` | `1abb354` |
  | `a54061b` | `4c5cd25` |
  | `d99f213` | `f4e00e1` |
  | `8a856b3` | `98f3433` |
  | `533da17` | `d803213` |
  | `377d7d4` | `89c68a3` |
  | `7c14888` | `f907a7a` |
  | `2d406db` | `7c0e278` |
  | `b6d0bb2` | `595cc06` |

  `LICENSE` carries the Apache License 2.0 text as GitHub generated it in the
  remote's initial commit. `NOTICE` names the copyright holder and the ZMeta
  derivation with no compatibility claim. `.gitattributes` normalizes line
  endings to LF. `.gitignore` gains editor, OS and agent residue. The CI
  workflow declares a read-only token. `AGENTS.md` section 4 gains one
  sentence: the repository's own coordinates, its remote, its account and the
  upstream projects it cites, are not handles under the rule against writing a
  handle into a tracked file, and the D-001 scan is written not to refuse them.
  `README.md` states the license and the model by which the public repository
  is updated. The branch is `main`. The
  worklog moves its oldest entry to the archive without edit and gains this
  commit's entry, which records the rewrite in full.

  Validation: the five preflight validators, the hygiene self-test, the
  twelve-case telemetry suite, `git diff --cached --check`, the hook, and the
  kernel gate at 6 implemented, 0 failed, 1 stubbed, 5 pending, on the
  rewritten clone with this commit staged; a blob-level comparison of the two
  tips; a search of every rewritten commit for the removed values.

  **What did not change.** No doctrine criterion, no stamp, and no doctrine
  text beyond the hash tokens in six status lines; `doctrine/DOCTRINE_STATUS.md`
  changed in two hash tokens and nothing else. No schema, no policy, no
  connector, no validator logic. No voice edit is applied. Patches 2 through 4
  are still unapplied and patch 4 is still the operator's Class F decision. The
  D-001 repo scan is still a stub. Nothing collected, no connector executed, no
  platform touched.

- **2026-09-07. The example persona in the documents becomes fictional, and the
  records correct the patch state.**

  `docs/PLAINSIGHT-design.md`, `docs/PLAINSIGHT-FOUNDATION.md`,
  `docs/OSINT-COP-tool-review.md` and `docs/THE-GAMEPLAN.md` carried a worked
  example whose name and handles belonged to a real person, and one fixture
  string in `tools/tests/test_gate_log.py` reused the handle. On the operator's
  instruction of 2026-09-05 every value is replaced with a fictional one of the
  same length, fifty-five line pairs with no length difference, so the
  fixed-width mockups keep their alignment; six of the values are masked email
  hints that still carried the last letter of the old surname. A tree-wide search for every variant of the old
  values returns nothing. The values remain in `5d53973` and `d99f213`, which
  only a history rewrite removes.

  `.gitignore` gains `_voice-pass/`, where the 2026-09-05 voice pass writes its
  survivor files, so working material cannot enter a commit. The handoff
  corrects its statement that patches 2 through 4 still apply in order: since
  `377d7d4` one of patch 3's two `doctrine/HYGIENE.md` hunks anchors on a
  sentence that commit rewrote, and the other twelve hunks and patch 4 apply
  without it.
  The worklog moves its oldest entry to the archive without edit and gains this
  commit's entry, which records the voice pass harvest.

  Validation: the five preflight validators, the twelve-case telemetry suite,
  both forms of `git diff --check`, the hook, and the kernel gate at 6
  implemented, 0 failed, 1 stubbed, 5 pending, on the working tree and on the
  staged tree.

  **What did not change.** No doctrine file. No criterion, no stamp,
  `doctrine/DOCTRINE_STATUS.md` untouched. No schema, no policy, no connector,
  no validator logic. No voice edit is applied. Patches 2 through 4 are still
  unapplied and patch 4 is still the operator's Class F decision. The D-001
  repo scan is still a stub. Nothing collected, no connector executed, no
  platform touched.

- **2026-09-04. The tense rule becomes a gate, and the worklog archive opens.**

  `377d7d4` stated in `AGENTS.md` section 8 that the handoff is written in the
  tense of the tree the commit will create, and said in place that no gate
  enforced it. `tools/validate_hygiene.py` now does, for the checkable half:
  `HYGIENE_HANDOFF_PRE_COMMIT_TENSE` refuses "untracked" and "uncommitted" in
  `docs/plainsight_handoff.md`, case-insensitively, and offers the two legal
  moves in its refusal. Re-measured against `533da17`, that reaches thirteen of
  the fourteen lines that were wrong; the fourteenth had neither word, and
  `AGENTS.md` now says so as the half of the rule that stays a sentence.

  `--self-test` plants each word in four handoff-shaped lines and asserts the
  refusal, then asserts a clean sample passes, so deleting the check fails the
  test and widening it fails the test, which is design gate 1. The
  `validate-hygiene` target and the CI Housekeeping step both run it, and the
  kernel gate's description of the hygiene entry names the tense among what it
  covers. The check was not in `377d7d4` because landing it before the handoff
  rewrite would have refused the file being repaired; that ordering reason is
  gone.

  The worklog was at its ten-entry cap, so `docs/plainsight_worklog_archive.md`
  opens with the Wave 0 entry moved into it without edit, and the worklog gains
  this commit's entry. `AGENTS.md` section 5 names the tense among what the
  gates cover, and the handoff's section 0 answers the five questions for this
  commit. The archive's deferred row in `docs/THE-GAMEPLAN.md` section 2.2 is
  marked delivered, and the `Makefile` help line for `validate-hygiene` names
  the tense.

  Validation: the five preflight validators, the four self-test suites, the
  twelve-case telemetry suite, the hook, `git diff --check`, and the kernel gate
  at 6 implemented, 0 failed, 1 stubbed, 5 pending. The self-test was also run
  with the check's body removed and failed as designed.

  **What did not change.** No doctrine file. No criterion, no stamp,
  `doctrine/DOCTRINE_STATUS.md` untouched. No schema, no policy, no connector.
  The hook still does not run the telemetry test. Patches 2 through 4 are still
  unapplied and patch 4 is still the operator's Class F decision. The D-001 repo
  scan is still a stub. Nothing collected, no connector executed, no platform
  touched.

- **2026-09-04. The two process records are separated by tense, and the
  pre-commit tense is cleared from every file that carried it.**

  `docs/plainsight_handoff.md` described the tree as it stood before `d99f213`.
  Its state header read "the first build artifacts exist uncommitted", nine rows
  of its section 2 table marked artifacts written and untracked, and two more
  described already-committed files as carrying uncommitted edits. `d99f213`
  tracked the nine and committed the four edits, so a reader arriving at that
  table would have taken nine files git already held for work still to be
  committed.

  The cause is the closeout order rather than carelessness. Section 8 of
  `AGENTS.md` puts the battery first, then the records, then the commit, for a
  stated reason, and a handoff written in that order necessarily describes a
  tree the commit is about to change. Nothing is wrong with the order. What was
  missing is the instruction about tense, which section 8 now carries: the
  worklog describes the moment it was written, and the handoff describes the
  tree the commit will create. Two records written in one act at one moment
  differ by which tree each is true of, and each now says which. The rule also
  names the staging step that makes `git diff --cached --name-only` answer the
  question at the moment a maintainer is told to ask it, and it states in place
  that no gate enforces it, with the mechanism that would, its measured reach,
  and why that mechanism is a later change rather than this one.

  Section 8's opener claimed one local addition, and ZMeta's Handoff Standard is
  the five questions and nothing else, so the count was wrong before this change
  added to it. The opener now says what ZMeta contributes, which never needs
  recounting. Section 6's preamble gained a pointer, because it named both
  process records in one sentence, which is the conflation the new rule breaks.

  The same class of stale statement stood in four other places, and on the
  operator's instruction all four are corrected here. Patch 1 of the
  2026-09-03 review is applied whole: eighteen hunks across six doctrine
  files, each read and classed by effect before it landed. Fourteen are
  status-header, citation, or count corrections, and the five doctrine status
  headers no longer say NOT YET COMMITTED eight days after `5d53973` and
  `a54061b` landed them. Two reword a mechanism description without moving
  its obligation. One adds an enforcement-state paragraph to SS-14 item 6, the
  NEVER list, and that hunk was already stale when drafted: it named five
  preflight commands where the target ran seven, omitting the ontology
  validator and the telemetry test, and it is corrected in place. One hunk is named here
  rather than folded into the count. `doctrine/EGRESS.md`'s environment table
  changes what LOCAL reaches from "Nothing outside itself", which git, pip
  and CI already falsified, to "No third-party platform through a
  connector". No refusal moves, because EG-6 and the Execution Limits are
  what refuse and the row is descriptive, and it is named because a change to
  a rank-1 sentence about reach is the kind `CLAUDE.md` gate 2 says rarely
  looks like one. Patches 2 through 4 were re-verified to apply in order on
  top of the corrected tree.

  `README.md` no longer says nothing is built and nothing is committed, and
  its next action is the operator's four decisions and then Step 7 rather
  than a first commit that landed on 2026-08-27. `CONFORMANCE.md` counts six
  implemented and five pending as the aggregator does, and its rung 3 row
  says the ontology tool exists with its corpus mode deferred rather than
  that the tool does not exist. The `Makefile` and pre-commit comments each
  claimed the other ran the same battery; both now state that the hook runs
  six commands and preflight runs those six plus the telemetry test, which
  CI runs as a step of its own.

  A verification pass over the whole change before commit, seven lenses and
  six refuters, found the same tense in six more places, all corrected here:
  `AGENTS.md` section 5 said preflight and the hook run the same battery; the
  `Makefile` header named the ontology gate as pending;
  `.github/workflows/ci.yml` said two gates were the whole battery;
  `CONFORMANCE.md` section 2 said Step 7 was blocked on Steps 5 and 6 and
  described subdirectories a clone does not have; `doctrine/DOCTRINE_STATUS.md`
  marked `spec/layer-model.yaml` as to be written; and `docs/THE-GAMEPLAN.md`
  marked Step 7 BLOCKED, corrected there as the previous session corrected
  Step 6. The same pass corrected this entry's own arithmetic, its naming of
  the criterion patch 1 added a paragraph to, which is SS-14 item 6 and not
  SS-17, and the step the authorization schema belongs to, which is Step 8 and
  not Step 7, an error carried in from the review's `DECISIONS.md`.

  `docs/plainsight_worklog.md` gains the entry that `8a856b3` and `533da17`
  owed. `8a856b3` moved `AGENTS.md`, this file, `docs/THE-GAMEPLAN.md` and the
  handoff, and `533da17` corrected two honesty defects in this file. Neither got
  a worklog entry, which is the same section 8 obligation missed from the other
  side. `533da17` has no entry in this file either, and by the rule its own
  commit added it cannot be given one. The 2026-09-03 worklog entry is
  untouched, closing line included. It was true when it was written, and a
  process record is added to rather than restyled. The worklog now holds ten
  live entries against its ten-entry cap, so the next closeout archives the
  oldest before it adds one.

  Validation: the full battery at `533da17` and again after these edits. The
  five validators in the preflight battery are green. The three self-test suites
  are green, with 60 deliberate layer-model breaks all refused, 48 of them by
  the expected code alone, 16 ontology breaks refused, and 6 cast breaks
  refused. The twelve-case telemetry suite is green, and the kernel gate reports
  6 implemented, 0 failed, 1 stubbed, 5 pending.

  One measurement this commit records that no file in the tree carried before
  it: the four review patches in
  `Z-ISR/_session-artifacts/2026-09-03-plainsight-doctrine-review-2/` were
  applied in sequence onto a scratch clone, all four went in clean, and the
  patched tree returned the same kernel-gate line. One figure differs, which is
  the doctrine criterion count at 59 against 58 here, because patch 4 defines
  EG-7. Knowing that a patch applies is not a reason to apply it. Patch 1
  landed because the operator instructed it, and patch 4 remains the
  operator's decision.

  **What did not change.** No criterion's obligation, and no stamp.
  `doctrine/DOCTRINE_STATUS.md` changed in three lines of fact: which commits
  its rows landed in, how the unstamped items are counted, and that the D6
  file now exists. Its stamps are as they were on 2026-08-27. Rank 1 changed in wording only. Patches 2
  through 4 are still unapplied, and patch 4 is still the operator's Class F
  decision. The hook still does not run the telemetry test, because adding it
  is a mechanism change the operator has not made. The tense rule is a
  sentence and its check is owed. The D-001 repo scan in
  `tools/validate_retention.py` is still a stub. No schema, no policy, no
  connector. Nothing collected, no connector executed, no platform touched.

- **2026-09-04, `8a856b3`. The changelog this repository owed, and the handoff
  standard.** *(Written in the commit after, which is the last entry to do so.)*

  This file did not exist, and the register had listed it since Wave 0. It was
  missed because this repository named it in one row of its own documentation
  matrix, the Schema row, for an artifact that does not exist yet, while
  `ZMeta/zmeta-spec/AGENTS.md` names it first among the surfaces that move when
  any governed artifact changes. The matrix now states that inheritance on every
  row rather than in one.

  `AGENTS.md` gained section 8, a handoff standard carrying the five questions a
  completed change leaves answerable, and the rule that a closeout is one act:
  the battery, then the records, then the commit, in that order. One clause there
  is not inherited and is the reason the four doctrine patches from `d99f213` are
  still unapplied: a closeout commit carries no Class F change the operator has
  not decided, because a closeout that quietly includes a doctrine amendment has
  made the ratification a formality.

  `docs/plainsight_handoff.md` gained section 0, answering those five questions
  for `d99f213`.

  Validation: the hygiene gate refused this change three times before it passed,
  on em dash connectors copied from the parent repository's changelog, which its
  voice standard permits and this one forbids. That is the gate working on a file
  it had never seen.

  **What did not change.** No governed artifact. No doctrine criterion amended,
  nothing stamped, `doctrine/DOCTRINE_STATUS.md` as it was on 2026-08-27.

- **2026-09-04, `d99f213`. The owed review runs, Steps 4 through 6 land, and
  the repository gets its first test.** *(Written in `8a856b3`, the commit after.)*

  The 2026-08-27 entry below closed with an obligation: four of the five doctrine
  files and five of the criteria had no adversarial review. That review ran as
  five lenses paired with five verifiers instructed to refute, and a second
  review ran over the layer model this session produced. **92 doctrine findings:
  21 confirmed, 35 downgraded, 27 refuted, deduplicating to two blockers and six
  majors. 31 layer-model findings: three blockers, 29 repaired, two recorded as
  readings.** Both records, with every verdict and its quoted evidence, are in
  `Z-ISR/_session-artifacts/2026-09-03-plainsight-doctrine-review-2/`.

  Both doctrine blockers are one defect: SS-4's required-field table and SS-1's
  N0 promotion clause still carried the S0-to-S2 reading the operator overrode on
  2026-08-26, and SS-4's table is what the Step 7 authorization schema compiles
  from. **Neither is fixed in this commit.** They are drafted as patch 2 of four
  in the review directory, because doctrine is amended by ratified item and an
  agent may draft a Class F change and never decide one.

  New governed artifacts: `spec/layer-model.yaml` enumerates the nine event types
  D6 stamped, which no governed file had listed, and is the single source the
  Step 7 schema and policy generate from; `ontology/selectors.yaml` is D2 in one
  file at nineteen selectors, five of them marked PROPOSED because an addition to
  a closed vocabulary is the operator's to ratify; `synthetic/CAST.md` and
  `synthetic/GROUND_TRUTH.yaml` are the Step 4 cast, DRAFT and UNSEALED;
  `CONFORMANCE.md` states the not-ZMeta claim and marks three of the four
  licensing conditions absent rather than pending.

  New mechanisms: `tools/validate_layer_model.py` (33 checks, 60 self-test
  breaks), `tools/validate_ontology.py` (16 breaks), `tools/validate_cast.py`
  (6 breaks plus a placeholder scan that refuses a filled selector while the cast
  is unsealed), and `tools/tests/test_gate_log.py`, the first test in this
  repository, whose twelve cases exercise HY-1 and RT-19 against the recorder.
  Seven of the recorder's constraints were deliberately broken and all seven
  refused; three of those breaks were corrections rather than confirmations,
  because the rule that a telemetry record never carries the matched value rested
  on caller convention, the tuple both criteria credit as the mechanism dropped
  nothing, and the TTL swept only on write.

  Surfaces that moved: spec, ontology, synthetic, tools, the gate battery
  (`Makefile`, `.githooks/pre-commit`, `.github/workflows/ci.yml`,
  `tools/validate_conformance.py`), the register in `docs/THE-GAMEPLAN.md`,
  `AGENTS.md` section 5, `README.md`, and both process records.

  Validation: all six implemented kernel-gate checks green, all three self-test
  suites green, the twelve-case test suite green, the pre-commit hook green, and
  `git diff --check` clean. The kernel gate goes from two implemented checks to
  six, with one stub and five pending, and a stub is still not counted as a pass.

  **What did not change.** No doctrine criterion was amended. No conclusion or
  basis was stamped. `doctrine/DOCTRINE_STATUS.md` is untouched, so every
  mechanism that reads it sees what it saw on 2026-08-27. The D-001 repo scan is
  still a stub. Nothing collected, no connector executed, no platform was
  touched, and no account exists.

- **2026-08-27, `a54061b`. Rank 1 grows to four files, and the gates get a
  pattern of life.** *(Backfilled 2026-09-04 from the commit and the worklog.)*

  `doctrine/EGRESS.md` (EG-1 to EG-6) and `doctrine/CREDENTIAL_LIFECYCLE.md`
  (CR-1 to CR-8) joined rank 1, answering what may leave from two directions:
  which environment case material may exist in, and which identity a third party
  permanently records as having looked. `doctrine/HYGIENE.md` (HY-1 to HY-4) is
  advisory and owns adjudicating the gates themselves. SS-19, SS-20, SS-21 and
  RT-19 were added, with SS-20 the finding of that session: the accounts that
  authenticate are a separate population from the accounts collected on, and most
  audited connectors cannot run without the former.

  Surfaces that moved: five doctrine files, `doctrine/DOCTRINE_STATUS.md`,
  `tools/gate_log.py` as a new mechanism, both validators, `Makefile`,
  `.gitignore`, `AGENTS.md`, `CLAUDE.md`, the register, and both process records.

  **What did not change.** No schema, no policy, no ontology, no connector. The
  kernel gate stayed at two implemented checks.

- **2026-08-27, `5d53973`. The governed repository, the doctrine foundation,
  and the doctrine gates.** *(Backfilled 2026-09-04 from the commit and the worklog.)*

  The repository was cut with `CLAUDE.md` advisory and `AGENTS.md` normative,
  change classes A through F with F defined by effect rather than by path, and the
  Execution Limits that keep an agent off a live platform.
  `doctrine/SUBJECT_SELECTION.md` (SS-1 to SS-18) and `doctrine/RETENTION.md`
  (RT-1 to RT-18) landed with every conclusion recorded and every basis
  deliberately unstamped. `doctrine/DOCTRINE_STATUS.md` is the pin of record, and
  mechanisms read it rather than the document they enforce, so an unstamped
  criterion refuses rather than permits.

  Three gates were written before the first commit rather than after:
  `tools/validate_doctrine.py`, `tools/validate_hygiene.py`, and
  `tools/validate_conformance.py`, whose `--kernel-gate` reports an unimplemented
  check as PENDING and never as a pass.

  **What did not change.** Nothing existed before this commit.
