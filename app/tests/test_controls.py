"""The negative-control meta-test.

A check is green only when its negative control has been seen to fail. Each
test module lists (control name, check, breaker) in CONTROLS. This module
applies every breaker in a fresh tmp_path and monkeypatch, runs the paired
check, and fails if the check stays green, because a check that passes with its
mechanism removed proves nothing (CLAUDE.md design gate 1).

It also fails when a module defines a check_ function that no control pairs
with, so a new claim cannot land without its control.

A check that fails only because helpers.refusal_of met a crash satisfies its
control only where CRASHES names that control and the exception. Any
AssertionError used to satisfy a control, so a breaker that made the code under
test raise turned its control red without removing the rule it names (the audit
of 2026-11-26, C1-02). Each row of CRASHES is a control whose removed rule
itself makes the call raise: a dropped constraint ends in the database's own
error, or a removed guard lets a later step fail. A row whose control now fails
without that crash fails the suite too, so the table names what the controls do
on this platform and nothing more.

COUNTS holds each module's number of controls, and the suite fails when a module
lists more or fewer (C1-06). A control swapped for another in one change keeps
the count and is not seen.
"""

from __future__ import annotations

import inspect

import pytest

from app.tests import (
    test_acts,
    test_boundaries,
    test_collection,
    test_corpus,
    test_door,
    test_http,
    test_kv,
    test_retention,
    test_retention_sweep,
    test_rollup,
    test_showcase,
    test_spine,
    test_static,
    test_store,
    test_watchdog,
)
from app.tests import helpers
from app.tests.helpers import CrashNotRefusal, Ctx

MODULES = (
    test_door,
    test_spine,
    test_retention,
    test_rollup,
    test_store,
    test_boundaries,
    test_kv,
    test_corpus,
    test_http,
    test_static,
    test_showcase,
    test_collection,
    test_acts,
    test_watchdog,
    test_retention_sweep,
)

ALL = [
    (m.__name__.rsplit(".", 1)[-1], name, check, breaker)
    for m in MODULES
    for (name, check, breaker) in m.CONTROLS
]

#: (module, control): the exception refusal_of met under that control, where the
#: removed rule's own consequence is the crash. Read from one whole run of this
#: file on Windows 11 with Python 3.14.0 on 2026-11-28, each row checked against
#: its breaker by two models: each breaker here makes its rule permit or restores
#: the code as it was before the fix, and what raises is a later step the rule
#: stood before.
CRASHES: dict[tuple[str, str], str] = {
    # the parse as it was before 9.35, which let a deep line escape
    ("test_door", "RecursionError not caught at the row parse"): "RecursionError",
    # the store's own constraint, once the rule before it is gone
    ("test_door", "case check removed"): "IntegrityError",
    ("test_door", "the overtake check removed"): "IntegrityError",
    # the test's own tripwire on socket creation, reached because check_bind permits
    ("test_http", "the bind check removed"): "RuntimeError",
    # bind_server as it was before 9.28, which let a port out of range reach the socket
    ("test_http", "a port outside the range left to main"): "OverflowError",
}


@pytest.mark.parametrize(
    "module,name,check,breaker",
    ALL,
    ids=[f"{m}: {n}" for m, n, _, _ in ALL],
)
def test_control_fails_its_check(module, name, check, breaker, tmp_path, monkeypatch):
    ctx = Ctx(tmp_path, monkeypatch)
    try:
        run_control(module, name, check, breaker, ctx)
    finally:
        ctx.close()


def run_control(module, name, check, breaker, ctx):
    """Apply the breaker, run the check, and return only when the check failed for a reason the control may
    claim; otherwise pytest.fail."""
    breaker(ctx)
    try:
        check(ctx)
    except CrashNotRefusal as exc:
        if CRASHES.get((module, name)) == exc.raised:
            return
        pytest.fail(
            f"{module}: under the control '{name}' the check failed only because the call raised {exc.raised} "
            "where a refusal belongs, and CRASHES does not name that for this control, so the breaker may have "
            "made the code crash without removing the rule it names (C1-02). Moves: make the breaker remove the "
            "rule itself, so the call returns or refuses wrongly; or, where the crash is the removed rule's own "
            f"consequence, add ({module!r}, {name!r}): {exc.raised!r} to CRASHES in app/tests/test_controls.py"
        )
    except AssertionError:
        if (module, name) in CRASHES:
            pytest.fail(
                f"{module}: under the control '{name}' the check failed without the crash CRASHES names for it, "
                f"{CRASHES[(module, name)]}. Moves: remove the row from CRASHES in app/tests/test_controls.py, "
                "since the control no longer needs it"
            )
        return
    pytest.fail(f"{module}: the check stayed green under the control '{name}', so it is not load-bearing")


def test_a_crash_crashes_does_not_name_fails_its_control(tmp_path, monkeypatch):
    """The refuter's plant of 2026-11-26: a breaker that makes the call raise rather than removing its rule."""
    def check(ctx):
        helpers.refusal_of(lambda: 1 / 0)

    ctx = Ctx(tmp_path, monkeypatch)
    try:
        with pytest.raises(pytest.fail.Exception, match="raised ZeroDivisionError where a refusal belongs"):
            run_control("test_plant", "a breaker that crashes", check, lambda ctx: None, ctx)
        monkeypatch.setitem(CRASHES, ("test_plant", "a breaker that crashes"), "ZeroDivisionError")
        run_control("test_plant", "a breaker that crashes", check, lambda ctx: None, ctx)
        monkeypatch.setitem(CRASHES, ("test_plant", "a breaker that crashes"), "KeyError")
        with pytest.raises(pytest.fail.Exception, match="CRASHES does not name that"):
            run_control("test_plant", "a breaker that crashes", check, lambda ctx: None, ctx)
    finally:
        ctx.close()


def test_a_crashes_row_its_control_no_longer_needs_fails(tmp_path, monkeypatch):
    """A row stays exact: a control CRASHES names that fails by a plain AssertionError fails the suite."""
    def check(ctx):
        raise AssertionError("the rule's own refusal is missing")

    ctx = Ctx(tmp_path, monkeypatch)
    try:
        run_control("test_plant", "a plain failure", check, lambda ctx: None, ctx)
        monkeypatch.setitem(CRASHES, ("test_plant", "a plain failure"), "TypeError")
        with pytest.raises(pytest.fail.Exception, match="remove the row"):
            run_control("test_plant", "a plain failure", check, lambda ctx: None, ctx)
    finally:
        ctx.close()


#: The number of controls each module lists, exact. test_every_check_has_a_control asks only that each check has one
#: control, so a second or third control for a check could be deleted unseen (the audit of 2026-11-26, C1-06). Every
#: deletion or addition now edits its row here, where review sees it; a floor missed a deletion beside an addition (the
#: second read of 2026-11-28, S2). A control swapped for another in one change keeps the count and is not seen.
COUNTS = {
    "test_door": 34, "test_spine": 26, "test_retention": 2, "test_rollup": 2, "test_store": 5, "test_boundaries": 4,
    "test_kv": 3, "test_corpus": 2, "test_http": 149, "test_static": 56, "test_showcase": 99, "test_collection": 55,
    "test_acts": 15, "test_watchdog": 5, "test_retention_sweep": 52,
}


def count_changes(counts: dict[str, int]) -> list[str]:
    """Each module whose control count differs from its row in COUNTS, or that has no row."""
    out = [f"{m}: {counts.get(m, 0)} controls where COUNTS says {n}" for m, n in COUNTS.items() if counts.get(m, 0) != n]
    out += [f"{m}: listed in MODULES with no row in COUNTS" for m in counts if m not in COUNTS]
    return out


def test_every_module_lists_the_controls_counts_names():
    counts = {m.__name__.rsplit(".", 1)[-1]: len(m.CONTROLS) for m in MODULES}
    found = count_changes(counts)
    assert not found, (
        "a module's controls changed: " + "; ".join(found) + ". Moves: restore a deleted control; or set that "
        "module's row in COUNTS in app/tests/test_controls.py to its new number in the same change, and the count "
        "in the app-tests entry's description in tools/validate_conformance.py with it"
    )


def test_a_deleted_or_added_control_is_seen():
    for module, n in COUNTS.items():
        for delta in (-1, 1):
            counts = dict(COUNTS)
            counts[module] = n + delta
            assert count_changes(counts) == [f"{module}: {n + delta} controls where COUNTS says {n}"]


def test_every_crashes_row_names_a_control():
    names = {(m, n) for m, n, _, _ in ALL}
    assert set(CRASHES) <= names, f"CRASHES rows that name no control: {sorted(set(CRASHES) - names)}"


def test_every_check_has_a_control():
    for m in MODULES:
        checks = {n for n, f in inspect.getmembers(m, inspect.isfunction) if n.startswith("check_") and f.__module__ == m.__name__}
        paired = {c.__name__ for _, c, _ in m.CONTROLS}
        assert checks <= paired, f"{m.__name__}: unpaired checks {sorted(checks - paired)}"
        plain = {n for n in dir(m) if n.startswith("test_")}
        for c in paired:
            assert f"test_{c[len('check_'):]}" in plain, f"{m.__name__}: {c} has no plain test"
