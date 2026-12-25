---
name: film-table-screens-smaller-window
description: "In console films, pages of tables are recorded in a smaller window (1280x720 at 3x) so their text is larger; diagram pages keep 1920x1080 with camera zooms"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 28f83529-1f82-43bc-99c9-597459993b73
  modified: 2026-11-24T23:05:00.014Z
---

Tyler, 2026-11-24, on the Optimize walkthrough sample (reviewed on his phone at 720p): "I think the zoom on the
screens for the gateway are great but the zoom on the screens for tables data are hard to read. They are too
spaced out and the screen shots need to be on a screen size that is smaller so that it's readable."

**Why:** a table spans the window's full width, with names at the left and figures at the far right. A camera
zoom cannot bring both into frame, and at 1920x1080 the figures are a few pixels tall on a phone.

**How to apply:** record a console page of tables, cards or lists in a 1280x720 window at three times the pixels
(the photograph is still 3840x2160, the text is one and a half times larger, the columns closer together). In the
Optimize walkthrough this is `TABLES` in `walkthrough/capture/lib.mjs`. Use spotlights on rows, not cameras, on
these pages. Keep 1920x1080 with eased camera zooms for diagram and live-traffic screens (he called the gateway
zooms "great"). 1280 is the floor: at 1152 wide the console wraps its four cards to two rows and headers wrap
(my measurement, 2026-11-24). Less fits vertically, so scroll to bring a table into view after the page has
opened whole. This refines the 1920x1080 rule in [[film-full-screen-first]]; whether 1.5x is large enough is his
call on the re-rendered sample. Related: [[film-still-camera]], [[film-gentle-pace]].

**Third round, same day.** After the 1280x720 cut Tyler said: "There is so much data that people aren't able to
follow. Can you somehow zoom in the data that is important or animate some of the data on the screens to make
your point". Larger text alone did not fix it: the problem is how much is on screen, not only its size.

**How to apply now:** every sentence that names a figure shows only that figure large. Where the data is compact
(cards, a short list), the camera goes in and a spotlight moves from item to item. Where a table sets a name and
its figures far apart, the film uses a lens: the row is ringed, the rest of the screen is dimmed to about 0.6,
and the row's spoken cells are cut from the photograph and set side by side at twice the size with their column
headings (`lenses` in `walkthrough/cues.json`, drawn by `film/film.js`; the recorder measures each cell by its
words with `cells()` in `capture/b-divide.mjs`). The lens uses the product's own pixels, so no words are added.
Third sample sent 2026-11-24; his reaction to the lens is open.
Tyler on the third sample (camera on compact data, lens on table rows), 2026-11-24: "Yeah it is better". He
did not say more, so treat the lens as accepted for the rest of the walkthrough, not as finished polish.
