// The act-key focus gate (the P6 read's A7, docs/PLAINSIGHT-design.md amendment 9.32).
//
// A page on another site that knows this server's port can open it in a new
// window and ask the user to type; a key pressed there runs this page's
// binding. The worst act a single key starts is one IGNORE, soft and
// reversible, and only where acts land. An act key therefore does nothing for
// FOCUS_GATE_MS after this window gains focus, unless the user has pressed a
// pointer in the window since; the key is not queued, and the line under the
// view says why. Every other key runs as before.
//
// This module touches no DOM, so a check runs it under node.

// One second, a reading of 2026-11-24 that awaits the maintainer's confirmation:
// the design gives no number, and the P6 read names an interval without one.
export const FOCUS_GATE_MS = 1000;

// The keymap actions that send an act, or open the Merge Sheet that sends one.
export const ACT_ACTIONS = Object.freeze(["promote", "exclude", "ignore", "note", "question", "revoke", "merge"]);

// True when an act key must do nothing: the action sends an act, this window
// gained focus less than FOCUS_GATE_MS ago, and no pointer was pressed in it
// since. focusedAt is the time of the last focus, or of the page's load;
// pointerAt is the time of the last pointer press, or null.
export function actKeyHeld(action, now, focusedAt, pointerAt) {
  if (!ACT_ACTIONS.includes(action)) return false;
  if (pointerAt !== null && pointerAt >= focusedAt) return false;
  return now - focusedAt < FOCUS_GATE_MS;
}
