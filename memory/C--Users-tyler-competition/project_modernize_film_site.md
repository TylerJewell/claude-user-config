---
name: modernize-film-site-placement
description: Where the modernize-console walkthrough film goes on akka.io; local previews built 2026-11-22, nothing published
metadata:
  type: project
---

Tyler approved on 2026-11-22 where the ten-minute walkthrough film goes on akka.io: (1) its own page
`akka.io/modernize` with station chapters, (2) a film band on `/platform/specify` under the stations section,
(3) on the home page a link under the IdeAItion band's play ring and an item on the content shelf. He said no to a
link on the console tour.

**State:** local previews only, NOT published. Sources changed (uncommitted): `website/modernize/page.html` (new),
`website/product-pages/specify.html` (section `#walkthrough`), `assets/site.css` and `site.js` (`.film`),
`website/home-video/band.html` (`.hv-more`, placeholder `<!-- hv-more -->`), `tools/hubspot/port_home_video.py`
(the idea band's swap adds the link), `website/home-content/bar.html` (the film replaces the MCP Gateway blog item;
my pick, his to change). `scratchpad/site-film-previews.py` rebuilds the previews in `scratchpad/preview/`
(`modernize.html`, `specify.html`, `home.html`), which play the film from the local render.

**Still his to settle:** all new wording is my draft (the Specify headline and sub, the link text "See how it
works: the ten-minute walkthrough", the note that the project is illustrative and parts are staged), and which
shelf item comes out.

**To publish when he asks:** write `port_modernize_page.py` on the pattern of `port_roi_page.py` (upload the MP4 and
a poster to hubfs `/website/modernize/` as `akka-modernize.mp4` and `akka-modernize-poster.jpeg`, publish slug
`modernize`), then `port_product_pages.py --live --push`, `port_home_video.py --push`, `port_home_content.py --push`,
and add a row to `website/README.md`. Related: [[project-modernize-console-film]], [[project-home-refresh-2026-11]].

**2026-11-22, later.** Tyler: "Push the modernize page First" and remove the home link ("It's confusing the play
button"). Done: `akka.io/modernize` PUBLISHED (page id 228290176827, template `custom-templates/modernize-film.html`,
film and poster in hubfs `/website/modernize/`, script `tools/hubspot/port_modernize_page.py`, inventory row added).
Verified live on desktop and phone sizes: autoplays muted, chapters seek with sound. A new page answered 404 for
several minutes after publishing before the CDN served it. The home link under the IdeAItion ring is removed for
good (band.html and port_home_video.py restored); do not propose a link under a play ring again. Still local
previews only: the Specify film band and the home shelf item.

**2026-11-22, all published.** Tyler: "Publish it." Live: the film band on `/platform/specify` (section
`#walkthrough`; its play behaviour is in `tools/product-pages/akp_embed.js`, the script the live pages embed, not
`site.js`) and the film on the home shelf in place of the MCP Gateway blog item. Both verified in a browser. The film
was then recut (third cut, 10:22) and re-uploaded; the bare hubfs URL served the new file at once. Lengths shown on
the Specify band and the shelf read 10:22.

**Title ruling 2026-11-22.** Tyler: "Remove references to the Akka console in the title and metadata on the modernize
page. No one cares that it is in the console. It's just Akka specify that does it all." The page is now titled
"Modernizing with Akka Specify" (title, og:title, HubSpot page name; description and the note no longer mention the
console), and the home shelf item carries the same title. Describe this film as Akka Specify at work, never as
something that happens "in the console". The Specify page's sentence under its film band still says "in the Akka
console" (raised with him).
