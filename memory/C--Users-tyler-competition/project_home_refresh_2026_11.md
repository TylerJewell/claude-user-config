---
name: project_home_refresh_2026_11
description: "Home page refresh published to akka.io 2026-11-19: IdeAItion film band under the hero, bands reordered, About Akka title on the demo band, content band replacing the four tiles and three buttons; committed b607a3e"
metadata:
  node_type: memory
  type: project
  originSessionId: 28f83529-1f82-43bc-99c9-597459993b73
  modified: 2026-11-19T22:44:04.999Z
---

Published to akka.io on 2026-11-19 at Tyler's explicit instruction ("go ahead and publish to akka.io").
Committed and pushed as b607a3e on 2026-11-19.

**What is live.** Home page order (`port_tour.HOME_ORDER`): hero, IdeAItion film band
(`widget_home_idea_band`, module Home Idea Band, film `/hubfs/website/home-video/akka-ideaition.mp4`, the 3:50
every-idea cut from [[project_platform_narrative_2026_11]]; since 16:40 the double-resolution render, encoded to 83 MB), Manulife, Deloitte, Integrated as
One, Dojo, About Akka film band (`widget_home_video_band`), Swiggy, cost band, John Deere, Tubi, content band
(`widget_home_content_band`, module Home Content Band). The four tiles and the three buttons sections are
removed (`port_tour.RETIRED`); with them went the "Request a Demo" and "Start Building" buttons at the foot.
The blog post "15 Techniques to Lower the Cost of AI" was retitled to title case (name, htmlTitle, body H1).

**Tyler's design decisions (2026-11-19).** Content band: the shelf of pictures in one dark framed panel over the
hero's looping animation, 8 items, title "How Akka Scales AI, Efficiently" (his wording). Film bands: a title
above the play ring at 24px ("IdeAItion" with AI in Spark Yellow, "About Akka"), play ring in River Blue because
it asks for an action. He rejected "Featured Films and Writing" and a plain blue gradient surface.

**How to change it.** Film bands: `website/home-video/band.html` is the About Akka band; `port_home_video.BANDS`
holds the IdeAItion band's substitutions; `port_home_video.py --video PATH [--band idea]` then `--push`.
Content band items: the `ITEMS` list in `website/home-content/bar.html`, then `port_home_content.py --push`
(`--images` uploads a local picture first). `website/home-content/preview.py` writes the live page with the
local sources in place for review. Layout and order: `port_tour.home_layout()`. Rollback snapshots of the
pre-publish home draft and the blog post are in gitignored `scratchpad/hs-out`
(`home-page-210655290656-20261119-143515.json`, `blog-post-222011865198-20261119-144236.json`).

**Render quality:** see [[feedback_no_double_render]].

The "Resources" eyebrow and the kind labels (Film, Blog, Guides, Video) were my drafts; Tyler accepted all wording and content on 2026-11-19.

Related: [[project_home_video_band]], [[project_console_tour]], [[feedback_local_previews_only]].
