---
name: project_ai_cost_article
description: "\"15 Techniques to lower the cost of AI\" is live at akka.io/blog/lowering-the-cost-of-ai; the local md/html drafts were destroyed 2026-10-14, so the HubSpot post is the only copy"
metadata:
  node_type: memory
  type: project
  originSessionId: e18cc3da-326f-4db8-9e89-803f8793386f
  modified: 2026-10-15T00:22:00.035Z
---

The pillar post is live at `akka.io/blog/lowering-the-cost-of-ai` (HubSpot post 222011865198,
main blog 162235293071). Tyler had the local drafts (`blog-technical/lowering-the-cost-of-ai.md`,
`.html`, and `blog-technical/img/`) destroyed on 2026-10-14; they were never committed.

**Why:** the published post is the finished article; the drafts were only an editing surface.

**How to apply:** edit the post through the HubSpot Blog Posts API (back up `postBody` first,
PATCH the draft, push-live). Its Table 2 maps the techniques to Akka solutions, header
"Akka solution". Much of Akka Optimize's value is described there. The words are Tyler's;
change them only with his approval ([[feedback_never_insert_my_words]]).

Standing rules for the post: never name the sovereign calculator (only `akka.io/calculator`);
attribute only Uber and Swiggy figures; no prices ([[feedback_no_pricing_in_positioning]]).
