---
name: feedback_no_single_bar_emphasis
description: "Internal and executive docs use the dark Akka styling; never emphasise a block with a single coloured bar on one edge (left or top); the case-study/prospect paper design is public-facing only (Tyler, 2026-12-06)"
metadata:
  node_type: memory
  type: feedback
  originSessionId: b3117b8a-0ab7-4078-84c9-5bbbf0909940
  modified: 2026-12-06T14:06:50.804Z
---

Never emphasise a box, callout or column with a single coloured bar on one edge: a gold/blue left bar on a
callout, a coloured left edge on a box, or a coloured top bar on a column. Tyler, 2026-12-06: "you are not allowed to
do boxes with a boundary as a single bar to emphasis. That breaks our rules." This extends the akka-page ban on cards
with a coloured bar across the top.

The white case-study / prospect paper design (`case-study.css`, `prospects/osfi-ai.html`) is public-facing styling.
Internal documents for the executive team use the dark Akka page styling (akka-page palette, Instrument Sans +
JetBrains Mono).

**Why:** Single-bar emphasis is a banned card pattern, and public styling signals a public document.

**How to apply:** Emphasise with type (size, weight, the yellow accent span), a thin table (hairline rules, a mono
label column, the statement beside it), or a full hairline border. Hairline rules between rows and a diagram axis are
fine. Related: [[feedback_no_bar_eyebrows]].
