---
name: feedback_no_double_render
description: "Films are published from the review-quality render (JPEG frames at 1x); no double-resolution \"final\" render unless Tyler asks"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 28f83529-1f82-43bc-99c9-597459993b73
  modified: 2026-11-20T00:44:56.828Z
---

Publish films from the review-quality render. Do not run a double-resolution render (`--final`, PNG frames at
3840x2160 scaled down) for the films on akka.io.

**Why:** on 2026-11-19 Tyler compared the IdeAItion film's review render with its double render, on his phone and
in an enlarged side-by-side, and said "I cannot tell the difference in quality on my phone so the double render
isn't needed for these videos." The two differed by under one brightness level in 255 per channel, and the web
encode removes most of that. The double render took 90 minutes for a 3:50 film; the review render takes minutes.

**How to apply:** "these videos" were IdeAItion and About Akka, the films on the akka.io home page. My reading is
that it holds for any film made the same way; run a double render only when Tyler asks for one. Related:
[[project_home_refresh_2026_11]], [[project_about_akka_conversion]].
