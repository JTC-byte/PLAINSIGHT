"""workspace_kv: the only table a UI gesture writes.

Keys come from a closed set, and each key takes one shape built from numbers,
closed tokens and uuids (SHAPES, amendment 9.32): focus a uuid, hops
1 to 3, drawer open or closed, scroll a number from 0 to SCROLL_MAX, sort a
column and an order, columns distinct columns, collapsed distinct sectors or
uuids. Any other value is refused (KV_VALUE_REFUSED), so no case material
reaches per-viewer state (doctrine/EGRESS.md EG-3). An analyst act is always a
PSE event and never a workspace row.
"""

from __future__ import annotations

import datetime as dt
import json

from app.model import sectors, web
from app.refusals import Refusal
from app.store import db

KEYS = ("scroll", "sort", "columns", "collapsed", "focus", "hops", "drawer")

#: Closed tokens a workspace view segment may name: view names, lineage directions, drawer states, sort columns
#: and orders, and sector tokens. Since amendment 9.32 a value is held to its key's shape in SHAPES, and this set
#: checks the route's view segment.
TOKENS = frozenset(
    {"dossier", "web", "paths", "lineage", "stream", "collection", "draft"}
    | {"back", "forward"}
    | {"open", "closed"}
    | {"ts", "selector_type", "kind", "node_id", "asc", "desc"}
    | set(sectors.SECTORS)
)


#: The columns a sort or a column list may name, and the orders a sort may take: the sort tokens of TOKENS split
#: into the two roles they play.
SORT_COLUMNS = frozenset({"ts", "selector_type", "kind", "node_id"})
SORT_ORDERS = frozenset({"asc", "desc"})

#: The largest scroll offset a workspace stores: Number.MAX_SAFE_INTEGER, the largest integer up to which a
#: browser's number holds every integer exactly, so that a value the page reads back is the value it wrote
#: (amendment 9.32).
SCROLL_MAX = 2**53 - 1


def _uuid(value) -> bool:
    return isinstance(value, str) and bool(db.UUID_RE.match(value))


def _int_in(value, low: int, high: int) -> bool:
    return isinstance(value, int) and not isinstance(value, bool) and low <= value <= high


def _distinct(value, each) -> bool:
    """A list of items that each pass `each`, no two the same once lowered, so a uuid in two letter cases is one."""
    return isinstance(value, list) and len({str(v).lower() for v in value}) == len(value) and all(each(v) for v in value)


def _scroll(value) -> bool:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return False
    return value == value and 0 <= value <= SCROLL_MAX


#: One shape per workspace key (the P6 read's A8, amendment 9.32). Every shape bottoms out in a number, a closed
#: token or a uuid, so no shape admits a string that could carry case material (EG-3). Before 9.32 every key
#: took any finite number, any boolean, any token or uuid, or a flat list of them, so `hops` stored 7 and `scroll`
#: an integer of 401 digits.
SHAPES = {
    "focus": _uuid,
    "hops": lambda v: _int_in(v, web.HOPS_MIN, web.HOPS_MAX),
    "drawer": lambda v: v in ("open", "closed"),
    "scroll": _scroll,
    "sort": lambda v: isinstance(v, list) and len(v) == 2 and v[0] in SORT_COLUMNS and v[1] in SORT_ORDERS,
    "columns": lambda v: _distinct(v, lambda c: isinstance(c, str) and c in SORT_COLUMNS),
    "collapsed": lambda v: _distinct(v, lambda c: (isinstance(c, str) and c in sectors.SECTORS) or _uuid(c)),
}


def legal_value(key: str, value) -> bool:
    """True when `value` has the one shape its workspace key takes. A key outside KEYS has no shape."""
    shape = SHAPES.get(key)
    try:
        return shape is not None and bool(shape(value))
    except TypeError:
        return False


def put(store, case_id: str, analyst: str, view: str, key: str, value) -> None:
    if key not in KEYS:
        raise Refusal("KV_KEY_REFUSED")
    if view not in TOKENS or not legal_value(key, value):
        raise Refusal("KV_VALUE_REFUSED", f"key={key}")
    if not store.attach_case(case_id, create=False):
        raise Refusal("CASE_NOT_HELD", "the workspace store creates no case database")
    now = dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
    store.conn.execute(
        "INSERT INTO workspace_kv (analyst, view, key, value_json, updated_at) VALUES (?, ?, ?, ?, ?) "
        "ON CONFLICT (analyst, view, key) DO UPDATE SET value_json = excluded.value_json, updated_at = excluded.updated_at",
        (analyst, view, key, json.dumps(value), now),
    )


def get(store, case_id: str, analyst: str, view: str) -> dict:
    if not store.attach_case(case_id, create=False):
        return {}
    rows = store.conn.execute(
        "SELECT key, value_json FROM workspace_kv WHERE analyst = ? AND view = ? ORDER BY key", (analyst, view)
    )
    return {r["key"]: json.loads(r["value_json"]) for r in rows}
