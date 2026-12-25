---
name: project_positioning_refresh_2026_11
description: "2026-11-14/15 positioning refresh and Specify page rebuild PUBLISHED to akka.io 2026-11-15 and committed as 1fd7159 (not pushed to GitHub)"
metadata:
  node_type: memory
  type: project
  originSessionId: 02a63f91-3e6b-4bee-b8f4-da03635323e9
  modified: 2026-11-14T20:23:13.868Z
---

On 2026-11-14 the positioning was refreshed from the modernize film storyboard (`website/demo/modernize/storyboard.md`) and the ROI film (`website/demo/roi/storyboard-v2.md`). The changes cover the llms files, the five product page sources, /efficiency, capabilities, 14 comparisons, guides (two new: what-discovery-finds, prove-a-rebuild-matches-the-original), the financial-services page, battlecard counts, the agentic-ai-frameworks post source and the footer (Cost Film link to /roi). They were built locally and left UNCOMMITTED and UNPUBLISHED for Tyler's review.

The review index is `_internal/site-review-2026-11-14/index.html`, and `changes.html` beside it shows every changed sentence. Rebuild `changes.html` with the scratchpad `build_review.py` logic: visible-text difflib against HEAD.

Corpus figures on explainability origin/main 345514de: 241 regulations and frameworks / 1,751 controls / 718 with a penalty (any `penalty_tier` other than n/a) / 91 regulations with a penalty. The financial-services subset is 48 regulations / 334 controls / 99 with a penalty. Count with the generator's glob `framework/regulations/*/controls*.yaml`. Matching only `controls.yaml` undercounts.

The who-maintains-the-system guide was deleted on 2026-11-14 at Tyler's direction, and a /guides redirect for it was added to redirects.py. The live page still needs unpublishing when this ships. The battlecard PDFs are rebuilt later, only when Tyler asks.

Tyler said on 2026-11-14 to ignore: the case-study "delivered and operated" wording, the "spec-driven delivery" and Delivery Methodology wording, and sourcing for the remaining unsourced figures. Never raise these again.

**2026-11-15: published to akka.io and committed as 1fd7159, not pushed to GitHub.** Live: the five product pages, capabilities, guides (who-maintains-the-system unpublished and redirected), footer Cost Film link, 14 comparisons, /efficiency, financial services, llms.txt and llms-full.txt. Pre-publish copies of the live pages are in `_internal/rollback-2026-11-15/`.

Decisions made that day: Specify hero "A software factory for every idea." (the definition says "for every idea" everywhere; the product-page platform tables carry a two-line short form); "Eval Matrix" is retired and reads "control matrix"; product pages use Instrument Sans only, no fixed-width type; console screenshots show one at a time under tabs, never shrunken rows; the Specify page has animated stages (`data-sg`, `data-tv`, `data-loop`, `data-cmp`) that honour prefers-reduced-motion, so Tyler sees still pictures on his machine.

Unscripted pages (comparisons, /efficiency, industries) are published by merging repo line edits into the live template with `scratchpad/port_edits_1115.py`, which never overwrites text that exists only in HubSpot. The footer partial source now says foundingDate 2009, matching live.

Tyler said on 2026-11-15 to ignore: the HubSpot-only FAQ sentence on the live comparisons, the battlecard PDFs, the live blog post, the sales decks' wording and the Safari phone check. Never raise these again.

Related: [[project_product_vs_offerings]], [[feedback_specify_is_tooling]], [[feedback_proof_points]], [[project_roi_page]].
