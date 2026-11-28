#!/usr/bin/env python3
"""Housekeeping gate: voice, structure, citations, and inventory reconciliation.

`CLAUDE.md` section 4 defines Register 1 for every tracked file, and until this
tool existed it was enforced by whoever remembered it. The README shipped in
Wave 0 with thirteen em-dash connectors in the same commit that codified the
rule forbidding them.

Not every rule in section 4 is mechanically checkable. Inversion for emphasis,
metaphor standing in for a checkable statement, and bolding used for rhythm need
a reader. This tool checks what a machine can check and says plainly which rules
it does not reach, rather than implying the file passed a full voice review.

One check here reads a single file for a single defect.
`docs/plainsight_handoff.md` shipped in three commits, `1abb354`, `4c5cd25` and
`f4e00e1`, describing the tree as it stood before each commit, calling
committed artifacts uncommitted and tracked files untracked. `AGENTS.md`
section 8 states the rule; this tool enforces the checkable half of it by
refusing either word in that file. It reaches thirteen of the fourteen lines
that were wrong at `d803213`, and the fourteenth, a sentence with neither word,
is caught at the closeout or not at all. `--self-test` plants each word and
asserts the refusal, so removing the check fails the test, which is design
gate 1.

One check reads every tracked YAML file for a key written twice in one
mapping. PyYAML keeps the last of the two values and drops the first without a
word, and every loader in this repository is PyYAML's, so a policy, a manifest
or the selector registry holding a key twice passed every gate while the gate
graded a value the file's author may not have meant (the handoff's known gap of
2026-11-14). Since 2026-11-26 the key written twice is refused as
`HYGIENE_YAML_KEY_REPEATED`, and `--self-test` plants one at the top of a
document, one in a nested mapping and one beside a merge key, and asserts each
refusal. A merge key `<<` is no repeat, and a file PyYAML loads that the check
cannot read is refused as `HYGIENE_YAML_KEY_UNCHECKED` rather than passed. The
file set is `git ls-files`, so the check needs git and PyYAML, and exits 2
without either or on a tracked YAML file that is not UTF-8.

Since 2026-11-27 every file the gate reads is read through one reader, so a
governed file, the artifact register, the handoff, the worklog or the Makefile
that is not UTF-8 is refused as `HYGIENE_TREE_UNREADABLE`, exit 2, naming the
file, where it ended the gate in a traceback and exit 1. The inventory reads no
tool named only in a Makefile comment, and `--self-test` refuses a tracked
Markdown file that no glob of the governed set reaches.

Since 2026-11-27 (amendment 9.36) a citation into a sibling repository, a
backticked path that opens with `../`, is read where it leads. It is resolved
from the parent of this repository's main checkout, found through git's common
directory, so a linked worktree, whose own parent holds no sibling, checks the
same citations the main checkout does. The sibling is the first directory
along the cited path that holds a `.git`. A citation whose sibling stands
there and whose path does not is refused as `HYGIENE_SIBLING_CITATION_BROKEN`.
A citation that leaves the disk before any repository is found, as in CI for
every sibling but the cloned zmeta-spec, is unchecked, and the ok line counts
it; a misspelt repository name is unchecked for the same reason. A name
in `RETIRED_SIBLINGS` is a repository that moved after a dated measurement
cited it, and a citation under that name is checked where it stands now, so
the measurements keep their words and a typo under an old name is still
refused.

Since 2026-11-28 (amendment 9.38) every action a tracked `.yml` or `.yaml` file
under `.github/` names, at a job, a job's step or a composite action's step, is
a 40-hex commit with its release written after it, as
`owner/repo@<sha> # v1.2.3`, an image digest for a container action, or a `./`
path in this repository. A tag or a branch can name other code on another day,
so a workflow that names one runs whatever it names on the day of the run; a
commit cannot. The actions are read from the YAML parse, and each must also be
written as a block-style `uses:` line, where the commit and the comment are
read: any other spelling is refused as `HYGIENE_ACTION_UNPINNED` at its line,
or as `HYGIENE_ACTION_UNREAD` when the line is not block style (the audit of
2026-11-24, R3-17). The comment is read for its form; whether it names the
release the commit is, is not checked. An `action.yml` outside `.github/` is not
read. `--self-test` plants each refused form and drives `check()` to show the
scan is called on the workflows.

Exit codes: 0 clean, 1 violations found, 2 the tree could not be read.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

try:
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import gate_log
except Exception:  # telemetry must never be able to break a gate
    gate_log = None

ROOT = Path(__file__).resolve().parents[1]

#: Governed prose. Everything here is Register 1.
PROSE_GLOBS = (
    "*.md", "doctrine/*.md", "docs/*.md", "spec/*.md", "conformance/*.md",
    # Since 2026-11-26: the Markdown beside the code, which was checked by hand only (the handoff's known gap).
    "app/*.md", "connectors/*/*.md", "conformance/connector-harness/*.md", "conformance/connector-harness/*/*.md",
    "conformance/gate/*.md",
    # Since the audit of 2026-11-26 (C2-08): the cast's prose, the one tracked Markdown file the globs above missed.
    # --self-test refuses a tracked Markdown file that no glob reaches.
    "synthetic/*.md",
)

#: Files exempt from the voice gate, with the reason. `docs/` carries four
#: documents moved in unchanged from before the repository existed, and
#: restyling them would falsify records of intent.
VOICE_EXEMPT = {
    "docs/DOCUMENT_STANDARD.md": "moved in unchanged; governs briefings, not repo prose",
    "docs/PLAINSIGHT-design.md": "moved in unchanged; rank 7 record of intent",
    "docs/PLAINSIGHT-FOUNDATION.md": "moved in unchanged; rank 7 record of intent",
    "docs/OSINT-COP-tool-review.md": "moved in unchanged; rank 7 record of intent",
    "docs/THE-GAMEPLAN.md": "moved in unchanged; rank 7 record of intent",
}

#: Register 1, the mechanically checkable half.
EM_DASH = "—"
CADENCE_RE = re.compile(r"^\s*(And|But|So)\b")
#: Policy-speak. CLAUDE.md section 4 warns that doctrine/ specifically attracts
#: this register and that a doctrine document written in it gets routed around.
POLICY_SPEAK_RE = re.compile(
    r"\b(shall not|shall be|must be deemed|hereinafter|aforementioned|"
    r"notwithstanding|pursuant to|for the avoidance of doubt)\b",
    re.I,
)

#: Rules this tool does not reach, printed on success so a green run is not
#: mistaken for a full voice review.
UNREACHED = (
    "inversion for emphasis",
    "metaphor standing in for a checkable statement",
    "mid-sentence bolding used for rhythm",
    "sentence fragments",
    "over-correction into passive voice, hedging, or padding",
)

#: Caps from the files' own headers.
HANDOFF_MAX_LINES = 400
WORKLOG_MAX_LIVE_ENTRIES = 10

#: The pre-commit tense. AGENTS.md section 8: the handoff is written in the tense
#: of the tree the commit will create, so neither word belongs in it. Matched
#: case-insensitively as a substring, in the shape of the em dash check above.
HANDOFF_TENSE_WORDS = ("untracked", "uncommitted")
HANDOFF_REL = "docs/plainsight_handoff.md"


#: Sibling repositories, or paths inside one, that no longer stand where a dated measurement in this repository
#: cites them, and where each stands now, relative to the parent of the main checkout. A citation under an old
#: name is checked there; the longest matching key wins, so a file moved inside a sibling takes a row of its own.
RETIRED_SIBLINGS = {
    # consolidated into zisr-producers on 2026-09-10, as README.md and AGENTS.md section 7 record
    "zisr-recon": "zisr-producers/recon",
    # the COP's old name; two dated rank-1 citations keep it, as README.md records
    "ZISR COP": "zisr-cop",
}

#: A backticked citation into a sibling repository: the sibling's name, then the path inside it.
SIBLING_REF_RE = re.compile(r"`\.\./([^`/]+)/([^`]*)`")

#: What may follow a cited path inside its backticks and is not part of it: a line number or range, or an anchor.
SIBLING_SUFFIX_RE = re.compile(r"(:\d+(-\d+)?|#.*)$")


def _cited_path(name: str, inside: str, retired: dict[str, str]) -> str:
    """The path a citation names, relative to the parent of the main checkout: the words after the first
    whitespace, a trailing line number and an anchor dropped, and the longest RETIRED_SIBLINGS key that leads
    it translated."""
    words = inside.split()
    path = SIBLING_SUFFIX_RE.sub("", words[0] if words else "")
    full = f"{name}/{path}".rstrip("/")
    for key in sorted(retired, key=len, reverse=True):
        if full == key or full.startswith(key + "/"):
            return retired[key] + full[len(key):]
    return full

#: The counts of the last run of sibling_citation_findings over the governed set, for the ok line.
SIBLING_COUNTS = {"checked": 0, "unchecked": 0}


PATH_REF_RE = re.compile(
    r"`((?:doctrine|docs|spec|schema|ontology|policy|tools|runner|conformance|"
    r"synthetic|connectors|app|release)/[A-Za-z0-9_./*-]+)`"
)


def registered_artifacts() -> set[str]:
    """Paths the artifact register plans, whether or not they exist yet.

    The register in `docs/THE-GAMEPLAN.md` is rank 7 and is a record of intent,
    which is the right authority for this question: it says what the program
    means to build. A citation to a planned artifact is legitimate. A citation
    to an unplanned one is a typo.
    """
    plan = ROOT / "docs" / "THE-GAMEPLAN.md"
    if not plan.is_file():
        return set()
    out: set[str] = set()
    for cited in PATH_REF_RE.findall(_read(plan)):
        out.add(cited)
        if "*" in cited:
            out.add(cited.split("*")[0].rstrip("/"))
    return out


class Finding:
    __slots__ = ("code", "where", "detail", "moves")

    def __init__(self, code, where, detail, moves):
        self.code, self.where, self.detail, self.moves = code, where, detail, moves

    def render(self) -> str:
        return (
            f"REFUSED {self.code}\n"
            f"  where: {self.where}\n"
            f"  what:  {self.detail}\n"
            f"  moves: {self.moves}"
        )


class Unreadable(Exception):
    """A file the gate reads could not be read as UTF-8, or the YAML check could not build its file set or load its
    parser, so the gate checked nothing past it."""


#: The legal moves printed with HYGIENE_TREE_UNREADABLE.
UNREADABLE_MOVES = (
    "re-save the file it names as UTF-8, or restore it from HEAD with git restore; "
    "where git or PyYAML is the cause, put git on PATH or install PyYAML"
)


def _read(path: Path) -> str:
    """A file's text. One that is not UTF-8, or cannot be opened, is refused as HYGIENE_TREE_UNREADABLE, exit 2,
    naming the file, where it ended the gate in a traceback and exit 1 (the audit of 2026-11-26, C2-05)."""
    try:
        rel = path.relative_to(ROOT).as_posix()
    except ValueError:
        rel = str(path)
    try:
        return path.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        raise Unreadable(f"{rel} is not UTF-8 ({exc.reason} at byte {exc.start}), so nothing past it was checked") from None
    except OSError as exc:
        raise Unreadable(f"{rel} could not be read ({exc.strerror or type(exc).__name__}), so nothing past it was checked") from None


def tracked_files(*patterns: str) -> list[str]:
    """Every tracked file matching one of `patterns`, from the index by `git ls-files`."""
    try:
        proc = subprocess.run(
            ["git", "ls-files", "-z", "--", *patterns],
            cwd=ROOT,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
    except OSError as exc:
        raise Unreadable(f"git could not be run ({exc}), so the tracked files were not listed") from None
    if proc.returncode != 0:
        raise Unreadable("git ls-files failed, so the tracked files were not listed: " + proc.stderr.strip()[:200])
    return sorted(n for n in proc.stdout.split("\0") if n.strip())


def sibling_base() -> Path:
    """The directory a `../` citation is read from: the root of this repository's main checkout, the parent of
    git's common directory. A linked worktree's own parent holds no sibling, so a citation read from it would
    lead nowhere on every machine (amendment 9.36)."""
    try:
        proc = subprocess.run(
            ["git", "rev-parse", "--path-format=absolute", "--git-common-dir"],
            cwd=ROOT,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
    except OSError as exc:
        raise Unreadable(f"git could not be run ({exc}), so the main checkout was not found") from None
    if proc.returncode != 0:
        raise Unreadable("git rev-parse failed, so the main checkout was not found: " + proc.stderr.strip()[:200])
    common = Path(proc.stdout.strip())
    return common.parent if common.name == ".git" else ROOT


def _sibling_repository(estate: Path, parts: tuple[str, ...]) -> Path | None:
    """The repository a sibling citation leads into: the first directory along its path that holds a .git, or
    None where the path leaves the disk before one is found. ZMeta is a folder of repositories, and CI clones only
    zmeta-spec into it, so a citation into another of them is unchecked there rather than refused."""
    here = estate
    for part in parts:
        here = here / part
        if not here.is_dir():
            return None
        if (here / ".git").exists():
            return here
    return None


def sibling_citation_findings(
    files: list[tuple[str, str]], base: Path, retired: dict[str, str] | None = None
) -> tuple[list[Finding], int, int]:
    """(findings, citations checked, citations unchecked) for the `../` citations in `files`, each a pair of
    a path and its text, read from `base`, the main checkout's root."""
    retired = RETIRED_SIBLINGS if retired is None else retired
    findings: list[Finding] = []
    checked = unchecked = 0
    for rel, text in files:
        for n, line in enumerate(text.splitlines(), 1):
            for name, inside in SIBLING_REF_RE.findall(line):
                if "*" in inside:
                    continue
                now = _cited_path(name, inside, retired)
                if _sibling_repository(base.parent, Path(now).parts) is None:
                    unchecked += 1
                    continue
                checked += 1
                if (base.parent / now).exists():
                    continue
                written = f"{name}/{inside}"
                where_now = "" if _cited_path(name, inside, {}) == now else f", read at ../{now} since it moved,"
                findings.append(
                    Finding(
                        "HYGIENE_SIBLING_CITATION_BROKEN",
                        f"{rel}:{n}",
                        f"cites ../{written}{where_now} and the sibling repository stands beside this "
                        "repository's main checkout without that path, so the citation leads nowhere",
                        "correct the path to where the file stands now; or, where the line is a dated record "
                        "that is never restyled, add the old path, or the repository's old name, to "
                        "RETIRED_SIBLINGS in tools/validate_hygiene.py with where it stands now",
                    )
                )
    return findings, checked, unchecked


def gate_inventory(makefile_text: str) -> set[str]:
    """The tools a Makefile target runs: each `python tools/x.py` outside a comment. A comment that names a tool
    satisfied the inventory before the audit of 2026-11-26 (C2-07), so a tool no target ran passed as gated."""
    code = "\n".join(line.split("#", 1)[0] for line in makefile_text.splitlines())
    return set(re.findall(r"python tools/(\w+\.py)", code))


def tracked_yaml() -> list[str]:
    """Every tracked .yaml and .yml file, from the index by `git ls-files`."""
    return tracked_files("*.yaml", "*.yml")


def yaml_key_findings(text: str, where: str) -> list[Finding]:
    """Refuse a key written twice in one mapping of one YAML text, at the line of its second writing.

    The same key in two different mappings, or in two documents of one stream, is no repeat, and a merge key
    `<<` is not read as a key at all, and a value key `=` is read as the key "=". A text PyYAML cannot parse is left to the validator that
    reads the file, which refuses it with its own code. A text PyYAML loads and this check cannot is refused as
    HYGIENE_YAML_KEY_UNCHECKED, so a file the check could not read is never counted as clean.
    """
    try:
        import yaml
    except ImportError:
        raise Unreadable("PyYAML is not installed, so no YAML file was checked") from None

    found: list[Finding] = []

    class RepeatLoader(yaml.SafeLoader):
        pass

    def mapping(loader, node, deep=False):
        seen = set()
        for key_node, _ in node.value:
            if key_node.tag == "tag:yaml.org,2002:merge":
                continue
            if key_node.tag == "tag:yaml.org,2002:value":
                key = "="
            else:
                key = loader.construct_object(key_node, deep=True)
            try:
                marker = ("k", key)
                hash(marker)
            except TypeError:
                marker = ("r", repr(key))
            if marker in seen:
                found.append(
                    Finding(
                        "HYGIENE_YAML_KEY_REPEATED",
                        f"{where}:{key_node.start_mark.line + 1}",
                        f"the key {str(key)[:60]!r} is written twice in one mapping. PyYAML keeps the last value "
                        "and drops the first without a word, so every gate here would grade a value the reader "
                        "may not see",
                        "delete one of the two lines, or merge their values under the one key; if both are "
                        "meant, give the second a key of its own",
                    )
                )
            seen.add(marker)
        return loader.construct_mapping(node, deep)

    RepeatLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, mapping)
    try:
        for _ in yaml.load_all(text, Loader=RepeatLoader):
            pass
    except yaml.YAMLError as exc:
        try:
            for _ in yaml.safe_load_all(text):
                pass
        except yaml.YAMLError:
            return found
        found.append(
            Finding(
                "HYGIENE_YAML_KEY_UNCHECKED",
                where,
                f"PyYAML loads this file and the repeated-key check could not read it ({str(exc)[:120]}), so "
                "no key after the point it stopped was checked",
                "rewrite the construct the check stopped at in plain mappings, or extend yaml_key_findings in "
                "tools/validate_hygiene.py to read it, with a --self-test case",
            )
        )
    return found


#: A block-style `uses:` line: the action it names, and the rest of the line. A commented-out line opens with `#`
#: and is not read.
USES_RE = re.compile(r"^\s*(?:-\s+)?uses:\s*['\"]?([^\s'\"#]+)['\"]?(.*)$")
#: owner/repo, or owner/repo/path, at a full 40-hex commit in lower case, and nothing after it.
PINNED_RE = re.compile(r"\A[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+(?:/[^@\s]+)?@[0-9a-f]{40}\Z")
#: A container action pinned by its image digest.
DOCKER_PINNED_RE = re.compile(r"\Adocker://[^@\s]+@sha256:[0-9a-f]{64}\Z")
#: The release the commit is, written after it: `# v5`, `# v5.1.0`, `# v6.3.0-beta.1`.
VERSION_COMMENT_RE = re.compile(r"\A\s+#\s*v\d+(?:\.\d+)*(?:-[0-9A-Za-z.]+)?\s*\Z")
ACTION_PIN_MOVES = (
    "pin it to the 40-hex commit its release tag names, in lower case, read with "
    "`gh api repos/OWNER/REPO/git/ref/tags/TAG` (peel an annotated tag through git/tags), and write the release "
    "after it as `# vX.Y.Z`; a container action takes `docker://IMAGE@sha256:DIGEST # vX.Y.Z`; an action kept in "
    "this repository is named by its ./ path"
)
ACTION_UNREAD_MOVES = (
    "write it as one block-style line, `uses: owner/repo@<40-hex commit> # vX.Y.Z`, under its step or job, so the "
    "release beside the commit can be read"
)


def _uses_values(doc) -> list[str]:
    """The `uses` values GitHub reads: a job's reusable workflow, a job's steps, and a composite action's steps.
    A key named uses anywhere else, under with: or env:, is not an action and is not returned."""
    found: list[str] = []
    if not isinstance(doc, dict):
        return found
    steps = []
    jobs = doc.get("jobs")
    if isinstance(jobs, dict):
        for job in jobs.values():
            if isinstance(job, dict):
                if "uses" in job:
                    found.append(job["uses"])
                if isinstance(job.get("steps"), list):
                    steps += job["steps"]
    runs = doc.get("runs")
    if isinstance(runs, dict) and isinstance(runs.get("steps"), list):
        steps += runs["steps"]
    found += [s["uses"] for s in steps if isinstance(s, dict) and "uses" in s]
    return found


def action_pin_findings(text: str, rel: str) -> list[Finding]:
    """Refuse each action a workflow or action file names by anything but a commit with its release beside it (R3-17).

    What GitHub reads is the YAML: the file is parsed, and each `uses` value at a job, a job's step or a composite
    action's step is an action. The release comment lives only in the text, so each such value must also be written
    as a block-style `uses:` line this scan reads, where its commit and its comment are checked; a value written in
    another form, a flow mapping, a quoted key, a key spaced before its colon, the value on the next line, is
    refused as unread rather than passed. A block-style line whose value the parse does not place at a job or a
    step, inside a run block or under with:, is no action and is not refused. The match is by value, not by place:
    such a line carrying an action's value and a release comment stands in for the action's own line, so the
    block-style rule and the comment are taken from it, while the commit is checked on every path. A value reached
    through a YAML alias counts once more than its lines, and is refused as unread."""
    import yaml

    try:
        doc = yaml.safe_load(text)
    except yaml.YAMLError as exc:
        first = str(exc).splitlines()[0] if str(exc) else type(exc).__name__
        return [Finding("HYGIENE_ACTION_UNCHECKED", rel,
                        f"the file does not parse as YAML ({first}), so the actions it names were not read. rule: "
                        "amendment 9.38", "fix the YAML; GitHub refuses a workflow it cannot parse")]
    wanted: dict[str, int] = {}
    for value in _uses_values(doc):
        key = value if isinstance(value, str) else repr(value)
        wanted[key] = wanted.get(key, 0) + 1
    out = []
    for n, line in enumerate(text.splitlines(), 1):
        m = USES_RE.match(line)
        if not m or not wanted.get(m.group(1)):
            continue
        target, rest = m.group(1), m.group(2)
        wanted[target] -= 1
        if target.startswith("./"):
            continue
        if (PINNED_RE.match(target) or DOCKER_PINNED_RE.match(target)) and VERSION_COMMENT_RE.match(rest):
            continue
        if PINNED_RE.match(target) or DOCKER_PINNED_RE.match(target):
            why = "a commit with no release written after it as `# vX.Y.Z`, so a reader cannot tell which release runs"
        else:
            why = ("a tag, a branch, or a commit not written as 40 lower-case hex digits and nothing more, which can "
                   "name other code on another day, so the job runs whatever it names on the day of the run")
        out.append(Finding("HYGIENE_ACTION_UNPINNED", f"{rel}:{n}",
                           f"`uses: {target}` names its action by {why}. rule: the audit of 2026-11-24, R3-17, "
                           "amendment 9.38", ACTION_PIN_MOVES))
    for value, left in sorted(wanted.items()):
        for _ in range(left):
            out.append(Finding("HYGIENE_ACTION_UNREAD", rel,
                               f"`uses: {value}` is written in a form this check reads only through the YAML parse, "
                               "so the release beside its commit cannot be read. rule: amendment 9.38",
                               ACTION_UNREAD_MOVES))
    return out


ACTION_COUNTS = {"files": 0, "actions": 0}


def governed_prose() -> list[Path]:
    seen: dict[Path, None] = {}
    for pattern in PROSE_GLOBS:
        for p in ROOT.glob(pattern):
            if p.is_file() and ".git" not in p.parts:
                seen[p] = None
    return sorted(seen)


def handoff_tense_findings(text: str, rel: str = HANDOFF_REL) -> list[Finding]:
    """Refuse the pre-commit tense in the handoff, one finding per line.

    Kept as its own function so ``--self-test`` can plant a word and assert the
    refusal without touching the file on disk.
    """
    out: list[Finding] = []
    for n, line in enumerate(text.splitlines(), 1):
        low = line.lower()
        for word in HANDOFF_TENSE_WORDS:
            if word in low:
                out.append(
                    Finding(
                        "HYGIENE_HANDOFF_PRE_COMMIT_TENSE",
                        f"{rel}:{n}",
                        f"describes something as {word!r}, which is the pre-commit tense. "
                        "The handoff is read next session against a tree in which the "
                        "commit exists, and three commits shipped one that called "
                        "committed artifacts uncommitted. AGENTS.md section 8 is the rule",
                        "state what the artifact is in the tree the commit creates, or "
                        "say where it lives if it lives outside the repository",
                    )
                )
                break
    return out


def em_dash_findings(line: str, where: str) -> list[Finding]:
    """Refuse an em dash in one line of governed prose.

    The check cannot tell an em dash used as a connector from any other use,
    so it refuses every one and its text says so, rather than stating a
    judgment it never makes (the audit of 2026-11-24, R3-24). Kept as its own
    function so ``--self-test`` can plant one and assert the refusal's words.
    """
    if EM_DASH not in line:
        return []
    return [
        Finding(
            "HYGIENE_EM_DASH_CONNECTOR",
            where,
            "an em dash appears in governed prose. CLAUDE.md section 4 avoids the em "
            "dash as a connector, and this check refuses every em dash outside the "
            "voice-exempt files, because it cannot tell a connector from another use",
            "use a comma, a colon, a semicolon, or a second sentence",
        )
    ]


def check() -> list[Finding]:
    findings: list[Finding] = []
    files = governed_prose()
    if not files:
        raise FileNotFoundError("no governed prose found under the repository root")

    for path in files:
        rel = path.relative_to(ROOT).as_posix()
        text = _read(path)
        lines = text.splitlines()

        # Structure applies to every file, exempt or not: a broken table is a
        # broken table regardless of who wrote the prose.
        for n, line in enumerate(lines, 1):
            if line.startswith("|") and not line.rstrip().endswith("|"):
                findings.append(
                    Finding(
                        "HYGIENE_TABLE_ROW_UNTERMINATED",
                        f"{rel}:{n}",
                        "a markdown table row does not end with a pipe, so the "
                        "table renders as prose from here down",
                        "terminate the row, or escape a literal pipe inside a cell as \\|",
                    )
                )

        if rel in VOICE_EXEMPT:
            continue

        for n, line in enumerate(lines, 1):
            findings.extend(em_dash_findings(line, f"{rel}:{n}"))
            if CADENCE_RE.match(line):
                findings.append(
                    Finding(
                        "HYGIENE_CADENCE_OPENER",
                        f"{rel}:{n}",
                        "a sentence opens with And, But, or So to carry cadence",
                        "start from the subject, or join the previous sentence",
                    )
                )
            m = POLICY_SPEAK_RE.search(line)
            if m and rel.startswith("doctrine/"):
                findings.append(
                    Finding(
                        "HYGIENE_POLICY_SPEAK",
                        f"{rel}:{n}",
                        f"doctrine prose uses the policy-speak form {m.group(0)!r}. "
                        "CLAUDE.md section 4: a doctrine document written in that "
                        "register reads as someone else's requirement and gets routed around",
                        "name the mechanism that enforces the rule and the test that "
                        "proves it fired",
                    )
                )

    # Citations, reconciled against the artifact register rather than against
    # the filesystem alone. A governed file legitimately names an artifact that
    # is planned and unbuilt: the authority order in CLAUDE.md and AGENTS.md is
    # a list of ranks, not an inventory of what exists today. What is not
    # legitimate is naming a path that exists in no register and on no disk,
    # which is a typo nobody notices until someone tries to follow it.
    registered = registered_artifacts()
    if not registered:
        findings.append(
            Finding(
                "HYGIENE_REGISTER_UNREADABLE",
                "docs/THE-GAMEPLAN.md",
                "the artifact register parsed to zero paths, so every citation would "
                "be judged against an empty inventory and this check would pass "
                "vacuously. An empty inventory proves nothing",
                "check the register tables, or update registered_artifacts()",
            )
        )
    else:
        for path in files:
            rel = path.relative_to(ROOT).as_posix()
            # The moved-in rank-7 documents predate this repository and cite
            # paths inside its siblings: zisr-recon's docs/ENTRY_CRITERIA.md,
            # the COP's tools/bridge/README.md. Those are real files in a
            # different tree, and judging them against this tree's register
            # produces noise rather than findings. They are exempt for the same
            # reason they are voice-exempt: they are records of intent, and
            # editing them falsifies what was true when they were written.
            if rel in VOICE_EXEMPT:
                continue
            text = _read(path)
            for n, line in enumerate(text.splitlines(), 1):
                for cited in PATH_REF_RE.findall(line):
                    if cited.endswith("/") or "*" in cited:
                        continue
                    if (ROOT / cited).exists() or cited in registered:
                        continue
                    findings.append(
                        Finding(
                            "HYGIENE_CITATION_UNREGISTERED",
                            f"{rel}:{n}",
                            f"cites {cited}, which does not exist and is in no artifact "
                            "register, so it is a path nobody can follow and nobody "
                            "has planned",
                            "correct the path, add the artifact to the register in "
                            "docs/THE-GAMEPLAN.md section 2.1 or 2.2, or create it",
                        )
                    )

    # Citations into a sibling repository, read where they lead from the main checkout (amendment 9.36).
    sibling_findings, SIBLING_COUNTS["checked"], SIBLING_COUNTS["unchecked"] = sibling_citation_findings(
        [(p.relative_to(ROOT).as_posix(), _read(p)) for p in files if p.relative_to(ROOT).as_posix() not in VOICE_EXEMPT],
        sibling_base(),
    )
    findings.extend(sibling_findings)

    # Caps the files set for themselves.
    handoff = ROOT / "docs" / "plainsight_handoff.md"
    if handoff.is_file():
        handoff_text = _read(handoff)
        findings.extend(handoff_tense_findings(handoff_text))
        n = len(handoff_text.splitlines())
        if n > HANDOFF_MAX_LINES:
            findings.append(
                Finding(
                    "HYGIENE_HANDOFF_OVER_CAP",
                    f"docs/plainsight_handoff.md ({n} lines)",
                    f"over its own {HANDOFF_MAX_LINES} line cap. ZMeta's handoff reached "
                    "2,080 lines carrying eleven superseded state sections, which is the "
                    "failure mode the cap exists to prevent",
                    "move superseded sections to the archive, or raise the cap in the "
                    "file's header and here together",
                )
            )

    worklog = ROOT / "docs" / "plainsight_worklog.md"
    if worklog.is_file():
        entries = re.findall(r"^## \d{4}-\d{2}-\d{2}", _read(worklog), re.M)
        if len(entries) > WORKLOG_MAX_LIVE_ENTRIES:
            findings.append(
                Finding(
                    "HYGIENE_WORKLOG_OVER_CAP",
                    f"docs/plainsight_worklog.md ({len(entries)} live entries)",
                    f"over its own {WORKLOG_MAX_LIVE_ENTRIES} entry cap",
                    "move the oldest entries to plainsight_worklog_archive.md without "
                    "editing them; a process record is never restyled",
                )
            )

    # A YAML key written twice, in every tracked YAML file.
    for rel in tracked_yaml():
        path = ROOT / rel
        if path.is_file():
            try:
                text = path.read_text(encoding="utf-8")
            except UnicodeDecodeError as exc:
                raise Unreadable(f"{rel} is not UTF-8 ({exc.reason}), so its keys were not checked") from None
            findings.extend(yaml_key_findings(text, rel))

    # Every action a tracked .yml or .yaml file under .github/ names, pinned to a commit with its release beside it
    # (R3-17, amendment 9.38). The files are filtered here rather than by a pathspec, which GIT_GLOB_PATHSPECS or
    # GIT_LITERAL_PATHSPECS would read another way.
    ACTION_COUNTS.update(files=0, actions=0)
    for rel in tracked_files():
        if rel.startswith(".github/") and rel.endswith((".yml", ".yaml")) and (ROOT / rel).is_file():
            text = _read(ROOT / rel)
            ACTION_COUNTS["files"] += 1
            try:
                import yaml

                ACTION_COUNTS["actions"] += len(_uses_values(yaml.safe_load(text)))
            except Exception:  # noqa: BLE001 - the scan below refuses a file it cannot parse
                pass
            findings.extend(action_pin_findings(text, rel))

    # Inventory reconcile, both directions. One direction finds half the drift.
    makefile = ROOT / "Makefile"
    if makefile.is_file():
        called = gate_inventory(_read(makefile))
        present = {p.name for p in (ROOT / "tools").glob("*.py")}
        for name in sorted(present - called):
            findings.append(
                Finding(
                    "HYGIENE_TOOL_NOT_IN_ANY_GATE",
                    f"tools/{name}",
                    "exists but no Makefile target runs it, so nothing makes it run",
                    "add it to a gate in the Makefile, or delete it",
                )
            )
        for name in sorted(called - present):
            findings.append(
                Finding(
                    "HYGIENE_GATE_CALLS_MISSING_TOOL",
                    f"tools/{name}",
                    "named by a Makefile target but does not exist, so the gate "
                    "fails for the wrong reason",
                    "write the tool, or remove it from the target",
                )
            )

    return findings


def self_test() -> int:
    """Break the tense constraint in memory and assert each break is refused.

    Design gate 1: a constraint is not done until a test fails when it is
    removed. Deleting the body of ``handoff_tense_findings`` fails the planted
    cases; widening it to refuse everything fails the clean case. The clean
    sample deliberately contains the opening clause of the one wrong line at
    ``d803213`` that carried neither word, so the test also records the reach
    limit.
    """
    global ROOT
    planted = (
        "| `spec/layer-model.yaml` | **Written, untracked.** 2,280 lines. |",
        "**Wave:** 0 committed, and the first build artifacts exist uncommitted.",
        "Uncommitted edits to the Makefile wire the three new gates.",
        "| `AGENTS.md` | Committed, plus an UNTRACKED section 5 edit. |",
    )
    clean = (
        "| `spec/layer-model.yaml` | **Committed in `f4e00e1`, and reviewed.** |\n"
        "The tree is clean at the commit that carries this file.\n"
        "Neither has been committed.\n"
    )
    failures = 0
    for line in planted:
        got = handoff_tense_findings(line + "\n", rel="<planted>")
        if len(got) == 1 and got[0].code == "HYGIENE_HANDOFF_PRE_COMMIT_TENSE":
            print(f"  refused  {line[:60]}")
        else:
            failures += 1
            print(f"  PASSED   {line[:60]}  (expected one refusal, got {len(got)})")
    got = handoff_tense_findings(clean, rel="<clean>")
    if got:
        failures += 1
        print(f"  REFUSED  a clean sample, {len(got)} finding(s); the check is wider than its rule")
    else:
        print("  ok       clean sample passes, including the sentence this check does not reach")
    # The em-dash refusal names its rule and claims no judgment it does not make.
    dash = "one clause " + EM_DASH + " and a second"
    got = em_dash_findings(dash, "<planted>:1")
    said = got[0].render() if len(got) == 1 and got[0].code == "HYGIENE_EM_DASH_CONNECTOR" else ""
    if "CLAUDE.md section 4" in said and "appears in governed prose" in said and not em_dash_findings("one clause, and a second", "<clean>:1"):
        print("  refused  a planted em dash, with its rule named")
    else:
        failures += 1
        print("  PASSED   a planted em dash, or its refusal does not name CLAUDE.md section 4 and say what it saw")
    # A citation into a sibling is read where it leads, from a planted estate: two broken paths refused at their
    # lines, one under a retired name; a path that stands, and a retired name's root, pass; a sibling that is not
    # there is counted unchecked and not refused (amendment 9.36).
    import tempfile as _tempfile

    with _tempfile.TemporaryDirectory() as scratch:
        estate = Path(scratch) / "estate"
        (estate / "repo").mkdir(parents=True)
        (estate / "ZMeta" / "zmeta-spec" / ".git").mkdir(parents=True)
        (estate / "ZMeta" / "zmeta-spec" / "a.md").write_text("x\n", encoding="utf-8")
        (estate / "zisr-producers" / ".git").mkdir(parents=True)
        (estate / "zisr-producers" / "recon").mkdir()
        (estate / "zisr-producers" / "recon" / "now.md").write_text("x\n", encoding="utf-8")
        cites = (
            "`../ZMeta/zmeta-spec/a.md`\n`../ZMeta/zmeta-spec/b.md`\n`../zisr-recon/`\n`../zisr-recon/missing.md`\n"
            "`../Absent/x.md`\n`../ZMeta/zmeta-field-capture/`\n"
            "`../ZMeta/zmeta-spec/a.md:12`, `../ZMeta/zmeta-spec/a.md#top` and `../ZMeta/zmeta-spec/a.md section 4`\n"
            "`../zisr-recon/then.md`\n"
        )
        retired = dict(RETIRED_SIBLINGS, **{"zisr-recon/then.md": "zisr-producers/recon/now.md"})
        got, checked, unchecked = sibling_citation_findings([("<planted>", cites)], estate / "repo", retired)
    if [(f.code, f.where) for f in got] == [
        ("HYGIENE_SIBLING_CITATION_BROKEN", "<planted>:2"),
        ("HYGIENE_SIBLING_CITATION_BROKEN", "<planted>:4"),
    ] and (checked, unchecked) == (8, 2):
        print("  refused  two broken sibling citations, one under a retired name; a line number, an anchor, words "
              "after the path and a moved file pass; two are unchecked")
    else:
        failures += 1
        print(f"  PASSED   the planted sibling citations  (expected lines 2 and 4 refused, 8 checked and 2 unchecked; "
              f"got {[f.where for f in got]}, {checked} and {unchecked})")
    # In a linked worktree the citations are read from the main checkout, whose .git is a directory.
    if (sibling_base() / ".git").is_dir():
        print("  ok       sibling citations are read from the main checkout")
    else:
        failures += 1
        print(f"  PASSED   sibling citations are read from {sibling_base()}, which is not the main checkout")
    # A YAML key written twice, at the top of a document, in a nested mapping and beside a merge key, is refused
    # at its second line; the same key in two mappings, in two documents of one stream, or merged in, passes.
    for text, line in (("a: 1\nb: 2\na: 3\n", 3), ("top:\n  x: 1\n  y: 2\n  x: 4\n", 4),
                       ("base: &b {x: 1}\nd:\n  <<: *b\n  y: 1\n  y: 2\n", 5), ("=: 1\n=: 2\n", 2)):
        got = yaml_key_findings(text, "<planted>")
        if len(got) == 1 and got[0].code == "HYGIENE_YAML_KEY_REPEATED" and got[0].where == f"<planted>:{line}":
            print(f"  refused  a key written twice, at line {line}")
        else:
            failures += 1
            print(f"  PASSED   a key written twice at line {line}  (expected one refusal there, got {len(got)})")
    # The governed set reaches the Markdown beside the code, one file in each tree the globs of 2026-11-26 add.
    reach = {p.relative_to(ROOT).as_posix() for p in governed_prose()}
    beside = ("app/README.md", "connectors/sherlock/README.md", "conformance/connector-harness/README.md",
              "conformance/connector-harness/must-fail/README.md", "conformance/gate/README.md")
    missed = [rel for rel in beside if (ROOT / rel).is_file() and rel not in reach]
    if missed:
        failures += 1
        print(f"  PASSED   the voice check does not reach {', '.join(missed)}")
    else:
        print(f"  ok       the voice check reaches the Markdown beside the code ({len(beside)} files)")
    if yaml_key_findings("a: 1\nb:\n  a: 2\n---\na: 5\n", "<clean>"):
        failures += 1
        print("  REFUSED  one key in two mappings or two documents; the check is wider than its rule")
    else:
        print("  ok       one key in two mappings and two documents passes")
    if yaml_key_findings("base: &b {x: 1}\nd:\n  <<: *b\n  x: 2\n", "<clean>"):
        failures += 1
        print("  REFUSED  a merge key and the key it overrides; the check reads a merge as a repeat")
    else:
        print("  ok       a merge key and the key it overrides pass")
    # A text PyYAML loads and the repeat check cannot read, here a mapping that holds itself, is refused rather than
    # counted as clean.
    got = yaml_key_findings("a: &a\n  self: *a\n", "<loop>")
    if [(f.code, f.where) for f in got] == [("HYGIENE_YAML_KEY_UNCHECKED", "<loop>")]:
        print("  refused  a text PyYAML loads and the repeat check cannot read")
    else:
        failures += 1
        print(f"  PASSED   a text PyYAML loads and the repeat check cannot read  (expected one UNCHECKED, got {len(got)})")
    # Every tracked Markdown file is in the governed set, so a tree whose prose no glob reaches is refused here
    # rather than found by a reader (the audit of 2026-11-26, C2-08).
    outside = sorted(set(tracked_files("*.md")) - reach)
    if outside:
        failures += 1
        print(f"  PASSED   tracked Markdown no glob reaches: {', '.join(outside)}")
    else:
        print("  ok       every tracked Markdown file is governed prose")
    # A tool a Makefile comment names, and no target runs, is not in the inventory (C2-07).
    inventory = gate_inventory("# python tools/a.py\nt:\n\tpython tools/b.py  # python tools/c.py\n")
    if inventory == {"b.py"}:
        print("  refused  a tool named only in a Makefile comment, as in no gate")
    else:
        failures += 1
        print(f"  PASSED   a tool named only in a Makefile comment  (expected the inventory b.py alone, got {sorted(inventory)})")
    # Each action a workflow names is a commit with its release beside it, or a ./ path (R3-17, amendment 9.38).
    # Every refused form is planted once in a workflow of its own, and each legal form once, and the refusal's code
    # and line are compared, so a check that refuses for another reason or at another line is seen.
    sha = "fbc6f3992d24b796d5a048ff273f7fcc4a7b6c09"
    digest = "a" * 64

    def workflow(step: str) -> str:
        return "on: push\njobs:\n  j:\n    runs-on: x\n    steps:\n" + step + "\n"

    uses_cases = (
        ("      - uses: actions/checkout@v5", "HYGIENE_ACTION_UNPINNED"),
        ("      - uses: actions/checkout@fbc6f39 # v5", "HYGIENE_ACTION_UNPINNED"),
        (f"      - uses: actions/checkout@{sha}", "HYGIENE_ACTION_UNPINNED"),
        (f"      - uses: \"actions/checkout@{sha}\" # five", "HYGIENE_ACTION_UNPINNED"),
        (f"      - uses: actions/checkout@{sha}a # v5.1.0", "HYGIENE_ACTION_UNPINNED"),
        (f"      - uses: actions/checkout@{sha.upper()} # v5.1.0", "HYGIENE_ACTION_UNPINNED"),
        (f"      - uses: actions/checkout@{sha} # v5garbage", "HYGIENE_ACTION_UNPINNED"),
        ("      - uses: docker://alpine:3.20", "HYGIENE_ACTION_UNPINNED"),
        ("      - {uses: actions/checkout@v5}", "HYGIENE_ACTION_UNREAD"),
        ("      - uses :  actions/checkout@v5", "HYGIENE_ACTION_UNREAD"),
        ("      - \"uses\": actions/checkout@v5", "HYGIENE_ACTION_UNREAD"),
        ("      - uses:\n          actions/checkout@v5", "HYGIENE_ACTION_UNREAD"),
        ("      - ? uses\n        : actions/checkout@v5", "HYGIENE_ACTION_UNREAD"),
        (f"      - uses: actions/checkout@{sha} # v5.1.0", None),
        (f"      - uses: 'github/codeql-action/init@{sha}'  # v3.2.1-beta.1", None),
        (f"      - uses: docker://alpine@sha256:{digest} # v3.20", None),
        ("      - uses: ./.github/actions/local", None),
        ("      # - uses: actions/checkout@v5", None),
        ("      - run: |\n          uses: actions/checkout@v5", None),
        ("      - uses: ./x\n        with:\n          uses: actions/checkout@v5", None),
    )
    wrong = []
    for step, code in uses_cases:
        got = action_pin_findings(workflow(step), "<planted>")
        line = 6 if code == "HYGIENE_ACTION_UNPINNED" else None
        want = [] if code is None else [(code, f"<planted>:{line}" if line else "<planted>")]
        if [(f.code, f.where) for f in got] != want or (got and not got[0].moves):
            wrong.append((step.strip(), [(f.code, f.where) for f in got]))
    two = action_pin_findings(workflow("      - uses: a/b@v1\n      - uses: c/d@v2"), "<planted>")
    if [(f.code, f.where) for f in two] != [("HYGIENE_ACTION_UNPINNED", "<planted>:6"), ("HYGIENE_ACTION_UNPINNED", "<planted>:7")]:
        wrong.append(("two unpinned steps", [(f.code, f.where) for f in two]))
    reusable = action_pin_findings("on: push\njobs:\n  j:\n    uses: o/r/.github/workflows/x.yml@v1\n", "<planted>")
    if [(f.code, f.where) for f in reusable] != [("HYGIENE_ACTION_UNPINNED", "<planted>:4")]:
        wrong.append(("a reusable workflow at a tag", [(f.code, f.where) for f in reusable]))
    # Four refusals the forms above do not reach (the confirming read of 2026-11-28, S1): a container action by tag
    # with a release comment, a composite action's step, the same pinned value written once block-style and once in
    # a flow mapping, and a file that does not parse, one stream of two documents among them.
    more = (
        (workflow("      - uses: docker://alpine:3.20 # v3.20"), [("HYGIENE_ACTION_UNPINNED", "<planted>:6")]),
        ("runs:\n  using: composite\n  steps:\n    - uses: a/b@v1\n", [("HYGIENE_ACTION_UNPINNED", "<planted>:4")]),
        (workflow(f"      - uses: actions/checkout@{sha} # v5.1.0\n      - {{uses: actions/checkout@{sha}}}"),
         [("HYGIENE_ACTION_UNREAD", "<planted>")]),
        ("jobs: [\n", [("HYGIENE_ACTION_UNCHECKED", "<planted>")]),
        ("on: push\n---\njobs: {}\n", [("HYGIENE_ACTION_UNCHECKED", "<planted>")]),
    )
    for text, want in more:
        got = [(f.code, f.where) for f in action_pin_findings(text, "<planted>")]
        if got != want:
            wrong.append((text.strip().splitlines()[-1], got))
    if wrong:
        failures += 1
        print(f"  PASSED   an action not pinned to a commit with its release  (misread: {wrong})")
    else:
        print("  refused  twenty texts naming an action not pinned to a commit with its release, each at its line, "
              "as unread or as unchecked, and seven legal forms passed")
    # The gate's own check() reads the workflows: the scan is stood in for, and check() must call it on ci.yml and
    # return what it refuses, so a scan written and never called is seen.
    seen_rel, held_scan = [], globals()["action_pin_findings"]
    marker = Finding("HYGIENE_ACTION_UNPINNED", "<stand-in>", "planted by the self-test", ACTION_PIN_MOVES)

    def stand_in(text, rel):
        seen_rel.append(rel)
        return [marker]

    try:
        globals()["action_pin_findings"] = stand_in
        wired = check()
    finally:
        globals()["action_pin_findings"] = held_scan
    if ".github/workflows/ci.yml" in seen_rel and marker in wired:
        print("  refused  a uses: line in .github/workflows/ci.yml, through the gate's own check()")
    else:
        failures += 1
        print(f"  PASSED   the gate's check() over the workflows  (scanned {seen_rel}, its refusal returned: {marker in wired})")
    # A governed file that is not UTF-8 ends the gate as HYGIENE_TREE_UNREADABLE, exit 2, naming the file, and not
    # in a traceback (C2-05). The gate runs through main() over a scratch tree holding one such file.
    import contextlib
    import io
    import tempfile

    shipped_root, err = ROOT, io.StringIO()
    try:
        with tempfile.TemporaryDirectory() as scratch:
            ROOT = Path(scratch)
            (ROOT / "docs").mkdir()
            (ROOT / "docs" / "x.md").write_bytes(b"one line\n\xff\n")
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(err):
                rc = main(["--quiet"])
    except Exception as exc:  # noqa: BLE001 - a crash is this row failing, and is named
        rc = f"{type(exc).__name__}"
    finally:
        ROOT = shipped_root
    said = err.getvalue()
    if rc == 2 and "REFUSED HYGIENE_TREE_UNREADABLE" in said and "docs/x.md is not UTF-8" in said and "moves:" in said:
        print("  refused  a governed file that is not UTF-8, exit 2, naming it")
    else:
        failures += 1
        print(f"  PASSED   a governed file that is not UTF-8  (expected exit 2 naming docs/x.md, got {rc})")
    if failures:
        print(
            f"validate_hygiene --self-test: {failures} case(s) were not refused as claimed. A gate "
            "nobody has watched fail is an assumption (HYGIENE.md section 2)",
            file=sys.stderr,
        )
        return 1
    print(
        f"validate_hygiene --self-test ok: {len(planted)} deliberate breaks, {len(planted)} refused, "
        "and one clean sample passed; one planted em dash refused with its rule named; four keys written "
        "twice refused at their lines, and one key in two mappings and a merge key passed; a text the repeat "
        "check cannot read refused; two broken sibling citations refused, read from the main checkout; the voice check reaches the Markdown beside the code and every tracked Markdown "
        "file; a tool named only in a Makefile comment is in no gate; a governed file that is not UTF-8 exits 2; an "
        "action not pinned to a commit with its release refused, at its line or as unread, through check()"
    )
    return 0


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description="Housekeeping gate.")
    ap.add_argument("--quiet", action="store_true", help="Print only on failure.")
    ap.add_argument(
        "--self-test",
        action="store_true",
        help="Plant each pre-commit-tense word in a handoff line, an em dash, four keys written twice, a text it cannot read, "
        "two broken sibling citations, and twenty texts naming an unpinned action, and assert each refusal.",
    )
    args = ap.parse_args(argv)

    if args.self_test:
        try:
            return self_test()
        except Unreadable as exc:
            print(f"REFUSED HYGIENE_TREE_UNREADABLE\n  what:  {exc}\n  moves: {UNREADABLE_MOVES}", file=sys.stderr)
            return 2

    try:
        findings = check()
    except (FileNotFoundError, Unreadable) as exc:
        print(f"REFUSED HYGIENE_TREE_UNREADABLE\n  what:  {exc}\n  moves: {UNREADABLE_MOVES}", file=sys.stderr)
        return 2

    if gate_log:
        # One run record, then one detail record per finding. See the note in
        # tools/validate_doctrine.py and doctrine/HYGIENE.md HY-1.
        gate_log.record_run("hygiene", "refuse" if findings else "pass", count=len(findings))
        for f in findings:
            gate_log.record_finding("hygiene", code=f.code, where=f.where)

    if findings:
        for f in findings:
            print(f.render(), file=sys.stderr)
            print(file=sys.stderr)
        print(
            f"validate_hygiene: {len(findings)} violation(s). Voice rules: CLAUDE.md "
            "section 4. The handoff tense rule: AGENTS.md section 8.",
            file=sys.stderr,
        )
        return 1

    if not args.quiet:
        n = len(governed_prose())
        print(
            f"validate_hygiene ok: {n} governed files, {len(VOICE_EXEMPT)} voice-exempt, "
            f"{len(tracked_yaml())} YAML files with no key written twice, "
            f"{ACTION_COUNTS['actions']} action(s) in {ACTION_COUNTS['files']} file(s) under .github/ pinned to a commit, "
            f"{SIBLING_COUNTS['checked']} sibling citations found where they lead and "
            f"{SIBLING_COUNTS['unchecked']} unchecked because no repository stands where they lead"
        )
        print("  not checked by any machine, and still rules: " + "; ".join(UNREACHED))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
