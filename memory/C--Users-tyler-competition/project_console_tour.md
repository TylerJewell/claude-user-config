---
name: project_console_tour
description: "Console screenshot tour LIVE on akka.io since 2026-10-01 — home band + akka.io/platform/tour; sources in website/console-tour, published by tools/hubspot/port_tour.py"
metadata:
  node_type: memory
  type: project
  originSessionId: 142973b3-b8ea-40a7-a29a-fdc07e54141c
  modified: 2026-10-28T18:12:13.801Z
---

31 console screenshots (taken 2026-09-30, Loan Origination Assistant project) became a home-page
band and a full tour page. Sources are in `website/console-tour/`. Tyler had them published to
akka.io on 2026-10-01 with `tools/hubspot/port_tour.py`: page `platform/tour` and the module
"Home Tour Band" on the home page. IDs and flags are in PUBLISHING.md. On 2026-10-02 Tyler
supplied his titles and breadcrumbs for every screen and dropped one screen, leaving 30; those went live
the same day. Section definitions under the band rows are live too (Platform: "A single, shared
runtime for AI"; the other three are the taglines from the product pages' browser-tab titles).

Decisions Tyler made during review on 2026-10-01:
- Home band copy is his: title "An Integrated Platform"; subtitle "Orchestration · Guardrails ·
  Evaluations · Routing · Inference · Training · Streaming" (he typed asterisks as separators).
- Band shows a 31-segment progress bar, a small mono counter + breadcrumb, then four sections:
  Platform (Canvas/Services/Agents merged), Specify, Verify, Optimize. He rejected large yellow
  per-screen titles; he wants the counter kept.
- Tour page: title row sits between the section rail and the screenshot; no counter there.
- Home band order: hero, tour band, Manulife, Deloitte, Dojo, AI Spend calculator, Swiggy,
  John Deere, Tubi, four tiles, buttons. Four tiles always sit directly before the buttons.
- Full tour URL: https://akka.io/platform/tour (Tyler agreed 2026-10-01).

2026-10-28: the home band no longer rotates the tour screenshots. Tyler found 58 overwhelming; it now rotates
eight full-bleed stills (two each for Specify, Agent SDK, Verify, Optimize) rendered by a console session in
`ai-console/demo/stills/out`, copied into `website/console-tour/stills/` (gitignored) and published with
`port_tour.py --stills --push` (file manager /website/home-stills). His band decisions: no pause on hover;
the 8 progress segments are clickable; each still's headline sits beside the "n / 8" counter in small type
with no closing period; the "Platform" row became "Agent SDK"; title "Integrated as One". Clicks open the
tour at specs / system / conversations / spend. Check new renders for "EXT_PROC" ([[feedback_no_extproc_naming]]),
local paths, and text cut at the edges before publishing.

**Why:** He wants the product shown on the home page without scrolling, as a story across screens.

**How to apply:** Per-screen `title`/`caption` slots in `tour.js` stay empty until he writes them
([[feedback_never_insert_my_words]]). For title edits, put them in `tour.js` and run
`port_tour.py --push`. The production build has a prefers-reduced-motion guard, so on Tyler's
machine the crossfades show as cuts ([[feedback_reduced_motion]]).
