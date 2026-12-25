---
name: film_still_camera
description: Console and screen films hold the camera still in every shot; change framing only by a dissolve; never a constantly drifting or zooming camera
metadata:
  node_type: memory
  type: feedback
  originSessionId: 28f83529-1f82-43bc-99c9-597459993b73
  modified: 2026-11-20T21:31:07.488Z
---

In a film made of console or other text-heavy screens, the camera holds still within each shot. A change of framing
is a dissolve (or cut) to a new shot. No continuous pans, pushes or zooms.

**Why:** on 2026-11-20 Tyler watched the first picture of the modernization film
(`website/demo/modernize-console`), whose camera travelled and zoomed continuously on a spline, and said: "The way
the camera moves in and out and is constantly moving is causing me to get motion sickness. It's too dizzying."

**How to apply:** the engine in `website/demo/modernize-console/film/film.js` gives every shot its own fixed framing
and dissolves between shots; life comes from the spotlight, the pointer, typed text and the film's graphics. My
reading is that this holds for any screen-capture film. [[film_even_motion]] still governs a film whose camera does
move (the IdeAItion slides), but for console screens the answer is no camera motion at all. Do not bring back a slow
drift "for polish" without asking. Related: [[project_modernize_console_film]].
