---
name: film_native_photographs
description: Console screens in films are photographed at the exact size shown and placed pixel for pixel; never scale a photograph by a non-integer factor; keep the framing and zooms
metadata:
  node_type: memory
  type: feedback
  originSessionId: a959bed6-cd77-4cde-ac23-38374b7e59e2
  modified: 2026-12-05T12:31:05.154Z
---

A console photograph is shown either at exactly half its pixels (3840 shown at 1920) or photographed at the exact size the film shows it and placed pixel for pixel. A zoom gets its own photograph, taken at that framing's scale. Never shrink or enlarge a photograph by a non-integer factor.

**Why:** On 2026-12-05 Tyler saw soft text in the modernize v5 film's station screens. Those screens showed 3840 photographs at 90% under the station bar. He wanted them sharp and said "we cannot sacrifice the zoom": the framing and the zoom-ins stay, and the capture changes to fit them.

**How to apply:** v5/capture/lib.mjs `--native` sets deviceScaleFactor so that 1024 CSS px equals 1732 film px. It takes the zoom photograph with a CDP `Emulation.setDeviceMetricsOverride` at that framing's scale, through `Page.captureScreenshot`, because Playwright's screenshot resets the device scale. film.js places native photographs with no transform. Supersampling the render added only about 10% edge contrast and did not fix the softness. See [[film_akka_visual_rules]] and [[film_table_screens_smaller_window]].
