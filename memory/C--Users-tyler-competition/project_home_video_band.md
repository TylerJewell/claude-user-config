---
name: project_home_video_band
description: Demo film live on the akka.io home page since 2026-10-28 as an ambient band after Deloitte; how it is published and where the shared review copy lives
metadata:
  node_type: memory
  type: project
  originSessionId: c821d8ee-a846-4faf-823d-fb80f73a09ec
  modified: 2026-10-28T19:26:26.229Z
---

2026-10-28: Tyler's demo film (rendered in ai-console/demo/mock, finished MP4s arrive in Downloads as
akka-demo-mock-voiced.mp4) is LIVE on the akka.io home page as the "ambient" band (option C of three
local variations): muted, dimmed backdrop that plays while in view, a play button opening the film with
sound in an overlay, and a small pause control.

- Source: `website/home-video/band.html` (band:start/band:end). Publish: `tools/hubspot/port_home_video.py
  --video PATH` (public MP4 + poster to file manager /website/home-video; poster is stored as .jpeg) and
  `--push` (module "AKKA-2024/modules/Home Video Band.module", widget `widget_home_video_band`).
- Band order lives in `port_tour.HOME_ORDER`: hero, tour band, Manulife, Deloitte, video, Dojo, Swiggy,
  AI spend, John Deere, Tubi (Tyler's order). Pre-change home draft backed up in scratchpad/hs-out/.
- Reduced motion: Tyler chose 2026-10-28 that the backdrop autoplays for everyone, reduced motion
  included ("I want to see the motion on the home page"); only the zoom-in is dropped, and the pause
  control is the way to stop it. This overrides [[feedback_reduced_motion]]'s re-add-before-prod for this band.
- Shareable page since 2026-10-28: https://akka.io/demo (`tools/hubspot/port_demo_page.py --push`, source
  `website/demo/page.html`) plays the home band's MP4 muted on load with a "Click for sound" layer that
  restarts it with sound. Tyler chose to replace the old akka.io/demo -> /request-a-demo 301 (redirect id
  183000214652, deleted); content.lightbend.com/demo now lands on the film too. The old unlisted share
  pages (demo-film-d76ebf64/akka-demo.html and akka-demo-mock-voiced.html) forward to /demo. Never say "mock".
- HubSpot answers bot-like agents (Slackbot, LinkedInBot, headless Chrome) from an edge list of known pages
  ("X-Hs-Reason: 404 predicted at edge"); a newly created page can 404 for them for a while after real
  browsers see it. Test live pages in Playwright with a normal desktop user agent.

2026-11-19: the band is titled "About Akka" and sits between Dojo and Swiggy; a second band from the same
source, IdeAItion, sits under the hero (`port_home_video.BANDS`, `--band idea`). The current order is in
[[project_home_refresh_2026_11]], which supersedes the order listed above.

**How to apply:** a new cut is `port_home_video.py --video <mp4> --push`, then `port_demo_page.py --push` so
/demo moves to the new upload. Related: [[project_console_tour]], [[project_bae_edgewing_page]].
