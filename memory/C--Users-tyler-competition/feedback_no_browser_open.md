---
name: Don't auto-open browser after builds
description: Never launch a browser for Tyler — he keeps decks open and reloads himself; open only when he asks in that same message
metadata:
  type: feedback
  originSessionId: 8691089b-a0c3-4ec6-8e1c-4dfbd56f8805
  modified: 2026-07-18T15:18:40.433Z
---

Never run `start msedge`, `Start-Process msedge`, or any other browser-launching
command on your own initiative. Tyler keeps decks and generated pages open in Edge
and always reloads them himself.

An explicit "open these in Edge" applies to **that request only**. It is not standing
permission — do not reopen after a subsequent rebuild or fix, no matter how relevant
the change is to what he is currently reviewing.

**Why:** Every launch spawns new tabs and clutters the browser. Tyler has said "I will
always reload slides" — reloading is his job, not the assistant's. There is also no
first-build exception; the earlier version of this memory carved one out and it led to
unwanted launches.

**How to apply:** After `python builder/build.py ...` or any edit to a viewable page,
report what changed and stop. If a path is useful, print the `file:///` path as text
and let him open it. Related: [[feedback_deck_precommit_cleanup]],
[[feedback_reduced_motion]].
