---
name: project_roi_page
description: "akka.io/roi plays the total ROI film; source website/roi/page.html, published by tools/hubspot/port_roi_page.py"
metadata:
  node_type: memory
  type: project
  originSessionId: 02a63f91-3e6b-4bee-b8f4-da03635323e9
  modified: 2026-11-15T17:02:45.837Z
---

akka.io/roi is live (HTTP 200 on 2026-11-14) and plays the total ROI film muted on load, with a prompt that turns the sound on. The page source is `website/roi/page.html` and the publish script is `tools/hubspot/port_roi_page.py` (`--video PATH`, then `--push`). The film is built in `website/demo/roi/`, and its committed cut is `out/akka-total-roi.mp4`.

The 7:13 cut went live on 2026-11-15 (commit 830c6af) and Tyler announced it on LinkedIn the same day. After `--video`, the file search can still return the previous upload time, so the page's `?v=` stays stale. Check the live `akka-roi.mp4?v=` against the new upload time, and run `--push` again if they differ. HubSpot's page cache takes about a minute to update.

`website/README.md` is the inventory of every akka.io page with its source and publish command. Add a row to it whenever a page is added.

Related: [[project_home_video_band]], [[project_bae_edgewing_page]], [[project_rbc_overview_page]].
