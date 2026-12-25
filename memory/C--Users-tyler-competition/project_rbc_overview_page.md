---
name: project_rbc_overview_page
description: akka.io/rbc is a password-gated (akka-heart-rbc-payments), link-only page (noindex) playing the personalised RBC cheque-deposits overview film; sources in gitignored _internal/rbc
metadata:
  node_type: memory
  type: project
  originSessionId: 621255a6-2a82-4c43-950f-64266ce8e473
  modified: 2026-11-21T14:01:02.698Z
---

**TAKEN DOWN 2026-11-21 at Tyler's request.** The site page (id 225987793558) is unpublished (state DRAFT, still in
HubSpot) and the MP4 and poster in /website/rbc-overview are in the file manager trash; akka.io/rbc and both file
URLs return 404. The film is still on disk at `website/demo/rbc/film/out/rbc-overview.mp4`, and
`py -3 _internal/rbc/port_rbc.py --push <mp4>` would put the page back. The rest of this note describes the page
as it was while live.

2026-10-30: the RBC overview film (addressed to Ilya, Filip and the RBC team; rendered in
`ai-console/demo/rbc/film`, output `film/out/rbc-overview.mp4`) is live at https://akka.io/rbc. HubSpot
site page on coded template `custom-templates/rbc-overview.html`, `noindex, nofollow`, linked from nowhere, and password-gated with "akka-heart-rbc-payments" (Tyler, 2026-10-30; set in PAGE in port_rbc.py, so every --push keeps it). The MP4 URL itself is not gated.
MP4 and poster (title card at 3s) in file manager /website/rbc-overview (not indexable).

Same playback as akka.io/demo, not BAE: always starts muted with "Click for sound" over the film; the
first click restarts from 0:00 with sound. Source `_internal/rbc/page.html` + `port_rbc.py` (copied from
`_internal/bae/port_bae.py`), kept out of git because the repo is public and the film names the customer.
Temporary: Tyler plans to take the page down by end of day 2026-10-30. Taking it down means unpublishing the site page (id 225987793558) and deleting the MP4 and poster from /website/rbc-overview, since the MP4 URL works on its own.
No captions track; `film/out/rbc-overview.srt` exists if one is wanted.

**How to apply:** a new cut goes out with `py -3 _internal/rbc/port_rbc.py --push <mp4>`
(`--preview <mp4>` for a local check). Related: [[project_bae_edgewing_page]], [[project_home_video_band]].
