---
name: film_deck_language
description: "Presentation language rules — every title and body line a complete sentence, engineering statements not selling, never \"event store\" or \"design target\""
metadata:
  node_type: memory
  type: feedback
  originSessionId: 7af0dacb-5d1f-4484-b5fd-d0832845c40c
  modified: 2026-10-30T09:56:54.431Z
---

Tyler, 2026-10-30, on the RBC deck: "We never allow for that type of broken language. All titles should
be complete sentences, not broken." Also: "We shouldn't say event store anywhere. We never say The design
target — turn that subtitle into a clear engineering statement, not a selling statement."

**Why:** fragment headlines ("Fast, and still under control.", "Three tracks. One critical path.") and
noun-list subtitles read as marketing; Akka's language for engineers is plain, complete statements.

Later the same day: "don't try to write any language as if we are selling something." For a customer
working session the opening plays back what we heard and states the preliminary work plainly; the body is
the design and how it would operate. No claims ("fast", "under control", "prove"), no chips that pitch,
no negative framing ("no cloud stack", "not on the critical path").

**How to apply:** in decks and any presented text, every title, subtitle, panel sentence and bullet is a
complete sentence; questions are full questions. Labels, chips, table cells and figure captions may stay
short. Say what the system does ("All state persists to Postgres"), never pitch phrases. Never write
"event store" or "design target". Related: [[canvas-screen-design-rules]], [[film_akka_visual_rules]].
