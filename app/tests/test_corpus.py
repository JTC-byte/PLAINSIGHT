"""conformance/must-pass.jsonl ingested into a tmp store, counted.

The corpus tools/build_corpus.py generates holds 44 rows in one case. The
other counts below are what the store's projections make of that corpus,
each derivable from the corpus by reading it: they claim coverage of the
projection mechanism, not the truth of any identity in the fixture.
"""

from __future__ import annotations

import ast
import hashlib
import importlib.util
import inspect
from collections import Counter
from pathlib import Path

from app import config
from app.store import door
from app.tests import helpers
from app.tests.helpers import CASE, CORPUS, count, eid_of


def check_corpus_counts(ctx):
    s = helpers.Ctx.built(ctx)
    assert count(s, "SELECT COUNT(*) FROM event_skeleton") == 44
    assert count(s, "SELECT COUNT(DISTINCT case_id) FROM event_skeleton") == 1
    assert s.cases() == [CASE]
    reg = s.registry(CASE)
    assert reg["source_path"] == config.SYNTHETIC_SOURCES[0]
    assert reg["source_sha256"] == hashlib.sha256(CORPUS.read_bytes()).hexdigest()
    assert reg["synthetic"] == 1 and reg["environment"] == "LOCAL" and reg["state"] == "open"
    strata = Counter(r[0] for r in s.conn.execute("SELECT payload_stratum FROM event_skeleton"))
    assert strata == {1: 25, 2: 19}
    assert count(s, "SELECT COUNT(*) FROM event_payload") == 25
    assert count(s, "SELECT COUNT(*) FROM run") == 1
    assert count(s, "SELECT COUNT(*) FROM item") == 2
    assert count(s, "SELECT COUNT(*) FROM claim") == 4
    assert count(s, "SELECT COUNT(*) FROM coverage_interval WHERE state = 'closed'") == 1
    kinds = Counter(r[0] for r in s.conn.execute("SELECT kind FROM node"))
    assert kinds == {"selector": 4, "entity": 1, "referenced": 2, "cluster": 2, "candidate": 1}
    edges = Counter(r[0] for r in s.conn.execute("SELECT kind FROM edge"))
    assert edges == {"observed_about": 3, "proposes": 4, "member_of": 4, "excludes": 1}
    revoked = s.conn.execute("SELECT revoked_by_event_id FROM node WHERE kind = 'cluster' AND revoked_by_event_id IS NOT NULL").fetchall()
    assert [r[0] for r in revoked] == [eid_of("adjudicate-revoke")]
    assert reg["retain_until"] == "2026-03-16" and reg["frozen_until"] == "2026-05-15"


def break_corpus_reader_drops_a_row(ctx):
    real = helpers.corpus_events
    ctx.mp.setattr(helpers, "corpus_events", lambda: real()[:-1])


def _tool(name):
    """A tool module loaded from its file under a test-only name, so the import touches no gate state."""
    path = config.REPO_ROOT / "tools" / f"{name}.py"
    spec = importlib.util.spec_from_file_location(f"{name}_for_test_corpus", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def check_generated_checks_compare_bytes(ctx):
    """Each --check over a generated file compares bytes, so a CRLF rewrite of a file its writer emits with LF is
    stale (the audit of 2026-11-26, C6-03). Each case also passes the LF file, so the refusal is not vacuous."""
    lf, crlf = b"a\nb\n", b"a\r\nb\r\n"
    gen = _tool("generate_pse")
    ctx.mp.setattr(gen, "ROOT", ctx.tmp)
    ctx.mp.setattr(gen, "_refuse", lambda *a, **k: None)
    art = ctx.tmp / "artifact.json"
    for data, want in ((lf, 0), (crlf, 1)):
        art.write_bytes(data)
        assert gen.check_all({"x": "a\nb\n"}, {"x": art}, True) == want, f"generate_pse --check over {data!r}"
    corpus = _tool("build_corpus")
    ctx.mp.setattr(corpus, "ROOT", ctx.tmp)
    ctx.mp.setattr(corpus, "MUST_PASS", ctx.tmp / "must-pass.jsonl")
    ctx.mp.setattr(corpus, "MUST_FAIL", ctx.tmp / "must-fail.jsonl")
    ctx.mp.setattr(corpus, "render", lambda: ("a\nb\n", "a\nb\n"))
    corpus.MUST_FAIL.write_bytes(lf)
    for data, want in ((lf, 0), (crlf, 1)):
        corpus.MUST_PASS.write_bytes(data)
        assert corpus.main(["--check", "--quiet"]) == want, f"build_corpus --check over {data!r}"
    vdr = _tool("validate_divergence_register")
    ctx.mp.setattr(vdr, "RENDERED", ctx.tmp / "divergence-register.md")
    vdr.RENDERED.write_bytes(crlf)
    assert vdr.read_rendered() == "a\r\nb\r\n", "the rendering's CRLF endings were lost in the read"
    calls = {n.func.id for n in ast.walk(ast.parse(inspect.getsource(vdr.load_context)))
             if isinstance(n, ast.Call) and isinstance(n.func, ast.Name)}
    assert "read_rendered" in calls, "load_context no longer reads the rendering through read_rendered"


def break_check_reads_decoded_text(ctx):
    """Every read_bytes answers what read_text would, the comparison each tool made before C6-03."""
    ctx.mp.setattr(Path, "read_bytes", lambda self: Path.read_text(self, encoding="utf-8").encode("utf-8"))


def test_generated_checks_compare_bytes(ctx):
    check_generated_checks_compare_bytes(ctx)


def test_corpus_counts(ctx):
    check_corpus_counts(ctx)


def test_source_is_tracked_and_unmodified():
    rel = config.SYNTHETIC_SOURCES[0]
    assert door.git_tracked(rel) and door.git_unmodified(rel)


CONTROLS = [
    ("the corpus reader drops a row", check_corpus_counts, break_corpus_reader_drops_a_row),
    ("a --check reads decoded text", check_generated_checks_compare_bytes, break_check_reads_decoded_text),
]
