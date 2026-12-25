---
name: project_bae_edgewing_page
description: akka.io/bae is a link-only page (noindex) that autoplays the Edgewing demo film for BAE; sources kept in gitignored _internal/bae because the repo is public
metadata:
  node_type: memory
  type: project
  originSessionId: c821d8ee-a846-4faf-823d-fb80f73a09ec
  modified: 2026-10-28T18:12:19.105Z
---

2026-10-28: the Edgewing (BAE / GCAP) demo film is live at https://akka.io/bae, a HubSpot site page on the
coded template `custom-templates/bae-edgewing.html`, with `noindex, nofollow`, linked from nowhere. The MP4
and its poster are in file manager /website/bae-edgewing (not indexable). Source and publisher live in
`_internal/bae/` (page.html, port_bae.py; `--preview VIDEO` or `--push VIDEO`), kept out of git because the
competition repo is public and the URL is meant to be shared by link only. The film has its narration
burned in as caption cards, so no captions track is added.

Sound: browsers refuse unmuted autoplay for a visitor arriving from a link. Tyler chose (2026-10-28) that
the film autoplays muted under a "Click for sound" layer; the first click or tap turns sound on and
restarts the film from 0:00. Where the browser allows sound, it plays with sound and no prompt.

**How to apply:** a new cut goes out with `py -3 _internal/bae/port_bae.py --push <mp4>`. HubSpot can serve
the previous render for about a minute after a template change; poll with a fresh query string before
reporting it live. Related: [[project_home_video_band]].
