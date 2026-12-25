---
name: project_it_solutions_delivery_article
description: "The Transformation of IT Solutions Delivery With AI" published on akka.io/blog 2026-12-12
metadata:
  type: project
---

Published 2026-12-12 at https://akka.io/blog/the-transformation-of-it-solutions-delivery-with-ai (HubSpot post
230311420698, featured, band art option E `website/blog-band/it-solutions-delivery/blog-band-it-solutions-delivery-e.jpg`).
Source: `website/demo/it-solutions-delivery/blog/draft.md` → build.py → index.html; the HubSpot copy is made from
`blog-technical/it-solutions-delivery-with-ai.html` by `scratchpad/publish_it_solutions_delivery_post.py`.
A noindex preview also exists at akka.io/blog-preview/it-solutions-delivery-with-ai.

**How to apply:** a new post created by API gets publishDate 1970 unless set; PATCH the draft's publishDate and
push live, then PATCH the live post (publishDate, state PUBLISHED) so the prerendered blog index re-renders. Related: [[project_economics_of_modernization]], [[project_positioning_v3_decisions]].
