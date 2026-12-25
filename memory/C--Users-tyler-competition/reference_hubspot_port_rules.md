---
name: hubspot-port-rules
description: "Master ruleset for porting the 5 HubSpot decks (R1/R2/R4/R5/R6 + nav/deep-link/auditor). Applied by port_deck.py, verified by live-deck audit.py."
metadata: 
  node_type: memory
  type: reference
  originSessionId: 3d08e515-58c1-466b-a33d-317ee87442a6
  modified: 2026-07-28T16:40:44.836Z
---

Full rules doc lives at `HUBSPOT_PORT_RULES.md` in the repo root. Consult it
whenever touching deck source, port_deck.py, or the auditor.

Core rules:
- **R1** — 1400px width cap via `.inner` wrapper.
- **R2** — 78px header offset. All scroll targets `docTop(el) - 78`. NEVER
  bare `docTop(el)` — that pins section top to y=0 and the fixed header
  covers the title. Applies to `nav.js`, `nav-optimize.js`, `nav-specify.js`,
  and the inline nav scripts in `akka-overview/`, `akka-sdk/`, `akka-verify/`.
- **R4** — runtime `transform:scale` auto-fit. Origin `50% padTop` for
  left-anchored, `50% 50%` for centered. Floor 0.7. Skips `AUTOFIT_SKIP`
  sections that have designed internal scroll (e.g. `#cog-sticky`).
- **R5** — top-anchored layout, `padding-top:32px` non-sticky.
- **R6** — asset rewriting for relative `.html` links → `hubfs/demos/`.

Critical R4 pitfall (learned 2026-07-28):
- **NEVER** use `transform:translateY(...)` on the intro fade of a title slide
  or any element whose animation lands after R4's last measurement (1200ms).
  R4 measures via `Range.getBoundingClientRect()` which includes in-flight
  child transforms, so a stale scale + centering paddingBottom lock in
  against the pre-final-position state. When the last animation completes
  the group visibly shifts 10–20px. Fix: opacity-only fade-in on title
  slides (`heroFade` keyframe, or drop the `translateY(16px)` initial state
  entirely).

Auditor: `python tools/auditors/live-deck/audit.py [deck…]` at 1536×861.
Reports HEADER_CLIP, CUT_OFF (accounting for cookie banner), TITLE_X_DRIFT.
Known-expected fails: `#cog-sticky` (design), `#opt-closing +33` (cookie nick).

See [[reduced-motion]] — reduced-motion is enabled on Tyler's machine, so
animations that fire on his end are guarded by a media query. Keep the
guards off while iterating, put them back before publish.
