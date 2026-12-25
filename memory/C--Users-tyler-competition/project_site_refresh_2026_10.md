---
name: project_site_refresh_2026_10
description: "akka.io refresh plan in _internal/; decisions D1–D11 made 2026-10-13; Wave 1 install placements PUBLISHED 2026-10-13, review page _internal/wave1-preview/index.html"
metadata:
  node_type: memory
  type: project
  originSessionId: ed31f869-2eae-4444-a0c8-6d0408d3a9ef
  modified: 2026-10-14T00:58:57.550Z
---

On 2026-10-13 Tyler asked for an audit-and-plan (no implementation) covering core positioning,
llms.txt / llms-full.txt, and quiet placements of "install Akka from akka.ai" across akka.io.
The plan is `_internal/site-refresh-plan-2026-10.html`. The evidence (live HTML, llms snapshots,
and the 193-page long-tail TSV) is in `_internal/site-refresh-2026-10-data/`.

Structure: findings → decisions D1–D11 → positioning → llms → placements P1–P10 → waves →
verification. Tyler set the wave order on 2026-10-13: Wave 1 = all install placements (the support team
already tested the akka.ai install in the harnesses, so no fetch gate); Wave 2 = hygiene; Wave 3 = positioning; Wave 4 = long tail.

State on 2026-10-13, end of session:
- Done, with Tyler's approval: 54 unused tour images were deleted from HubSpot folder
  /website/platform-tour/. They included trace-exchange, which showed tyler.jewell@lightbend.com,
  and those were GDPR-deleted. `port_tour.py upload_images()` now uploads only the ids in tour.js
  (uncommitted).
- All decisions answered 2026-10-13. D1 one definition per solution, valued through the platform
  ([[feedback_solutions_valued_through_platform]]). D2 Specify = tooling. D3 console terms. D4 recount
  at publish, labelled "regulations and frameworks". D5 "since 2007". D6 no pricing in positioning.
  D7 unreleased = shipping ([[feedback_unreleased_as_shipping]]), which unblocks the tour install line.
  D8 akka.ai harness list. D9 redirects: /get-started, /get-started/build plus its copies → /install,
  and /platform-intro → /platform/overview. D10 /llms-all.txt → /llms-full.txt. D11 full product
  name everywhere; house-voice skill and compare guide updated (uncommitted).
- Still pending: whether the calculator's "$50,000 annual minimum" counts as pricing; Tyler's copy
  slots; go-ahead for the Wave 1 tooling and the redirects (recorded as decisions, not executed).

- 2026-10-13, later: Wave 1 executed LOCALLY at Tyler's request ("execute phase 1 and render it
  locally"). Review page with renders, open items, publish order, live checks and rollback:
  `_internal/wave1-preview/index.html`. Shared component: `tools/hubspot/install_line.py` +
  `install-line/` (sync rewrites marked blocks in repo pages; footer module carries it site-wide).
  New publish tools all build-only by default and refuse `data-tyler-slot` pages: port_install,
  port_home, port_chrome, port_guides, redirects, compare_install_chip; port_deck gained --push-live.
  Nothing published or committed. Open: 6 copy slots (/install H1 + list heading, 4 blog sentences),
  yes/no on the comparison chip (hero line DECLINED 2026-10-13: the bare line does not say where it goes), Verify button target, "Tested with" over 20 harnesses,
  header Copy label hidden below ~1520px.

- Local copy of akka.io for walkthroughs: `_internal/wave1-preview/site/` (fetch.py caches live
  pages, build_site.py applies published-vs-built diffs plus the new chrome, serve.py on :8701 and
  akka.ai on :8702). Tyler does not want a walkthrough checklist inside that local site; give him a
  short list in chat instead.
- Tyler's wording 2026-10-13: under the console screenshots (home tour band, /platform/tour) the line
  reads In your AI harness: "install Akka from akka.ai" COPY (component option lead=True). The mega
  menu shows a mini /install box (size "mini") under Install Akka.
- Tyler 2026-10-13: every install chip EXCEPT the footer's leads with "In your AI harness:" (footer
  keeps the bare › line). /install H1 is "Install Akka"; the command list was dropped. Attached bar
  under the tour screenshots approved.
- Earlier design question from Tyler (now answered by the lead): a bare "install Akka from akka.ai"
  line does not tell a visitor to paste it into an AI harness. Proposed: the "Your AI Harness" label (linked to /install) above
  chips, plus copied-state text in his words. Footer chip also duplicates closing chips on one screen.

- PUBLISHED 2026-10-13 ~16:00-16:40 UTC at Tyler's request: Install Line module, header/footer,
  /install (own template, indexable), akka.ai (template, playbook, new /setup landing page
  224279712269; mapping 221792602225 deleted), 15 redirects, home (Start Building + JSON-LD), 5 decks,
  45 guides, tour + home band, akka.io llms.txt/llms-full.txt install block, 3 blog posts + blog
  template (template only; built blog CSS differs from live and was NOT deployed), 12 comparisons.
  Rollback snapshot: _internal/site-refresh-2026-10-data/rollback-20261013-090455/ (incl. redirect ids,
  original blog snapshots). HubSpot re-rendered untouched pages with the new chrome on its own.
  Repo changes are uncommitted. Remaining: tour screenshots with local paths, docs/plugin alignment.

- Phase 2 (positioning) pieces DONE and PUBLISHED 2026-10-13: canon (piece 1); llms files + akka.ai
  What Akka is (2a), Specify as tooling (2b), released capabilities in console terms (2c); capabilities
  page (2d, every entry one line 390-1920px, breakpoints 1130/760, port_capabilities.py). Commits
  d6d0e71, f0c3513, 957a143 pushed. Tyler: one piece at a time; leave Delivery Methodology as is.
  Explorer block on 5 pages (piece 3, 2edbbec) and the overview (piece 4, 36bfd74) also published.
  Overview: Tyler kept the platform-slide subtitle and the "Akka" hero H1; the HubSpot htmlTitle is set
  by hand (port_deck push-live only rewrites it at its current value). Not changed yet: sales and
  Gartner decks still say "never goes down" and "Banks running in production"; bae-systems meta.
  Remaining Phase 2: solution page intros (SDK og/twitter, Specify, Verify, Optimize), /efficiency
  run-on-it lede, home metas, /sovereign price, company pages, /platform-intro 301, battlecard corpus figures.

**Why:** He wants to review the whole plan carefully before anything changes on the site.

**How to apply:** Decisions are made, but nothing beyond the tour-image cleanup has been executed on the site.
Run waves only on his go-ahead.
Mock slots marked "Tyler" need his words ([[feedback_never_insert_my_words]]).

- 2026-10-14: SDK and Specify solution pages, their metas, the "Define & Govern" explorer label and
  the llms files (no SDK cost claim) PUBLISHED; commit ee22947 pushed. Tyler keeps the Specify
  headlines ("Software, delivered.", "never drift", "Delivered in weeks."). Next: /platform/verify,
  then /platform/optimize. Still live with the SDK cost claim: blog post agentic-ai-frameworks.
- 2026-10-14: /platform/verify definition + Human terms PUBLISHED (cf9b285). The 79% tile is closed: never flag it ([[feedback_verify_79_stat]]).
- 2026-10-14: /platform/optimize meta + "every time it turns" + possessive + single H1 PUBLISHED (1eda218). All four solution pages done. Remaining Phase 2: /efficiency lede, home metas, /sovereign price, company pages, /platform-intro 301, battlecard corpus figures; plus blog agentic-ai-frameworks SDK claim and enablement retitle (awaiting Tyler).
- 2026-10-14: /efficiency cost section PUBLISHED (0f18c99) by patching the LIVE template custom-templates/efficiency.html (page 218791430150); the live template predates website/efficiency.html commit b89420b (2026-08-13: $1.67M vs $8.09M comparison + ~40 rewordings), which was never published. Ask Tyler before publishing the repo file wholesale.
- 2026-10-14: Home meta = platform statement (title unchanged); home value cards retargeted to /platform/overview (content_id 217977124424); /platform-intro page 216208594969 ARCHIVED (backup scratchpad/hs-out/platform-intro-page-216208594969.json), 301 redirect 224358652473 to /platform/overview; /platform-overview, /akka-agentic-ai-platform, /-akka-agentic-ai-platform repointed there. /why-akka keeps going to home (older rule 192532122008 wins). /sovereign SKIPPED by Tyler.
- 2026-10-14: Company pages PUBLISHED (HubSpot only; backups scratchpad/hs-out/company/): about-us meta "since 2007" + mission, toolkit review dropped from carousel; partners meta, no Lagom, form thank-you "contacting Akka"; contact-us meta, "an Akka subscriber"; request-a-demo meta; "respond almost as fast" subtitle removed (request-a-demo, get-started/contact); "LLMs may be random" sentence removed. Mega menu "provides a global insurance leader" (d3b734e). Kept for Tyler's words: about-us tagline "Distributed systems that feel local." and values line. Partners "serverless and VPC" wording confirmed current by Tyler. Partners already had one H1.
- 2026-10-14 Wave 4 decisions (Tyler): stories "Never Fail guarantee means Akka handles…" -> "The Akka Agentic AI Platform handles…"; comparisons keep "under a contractual SLA" with full name "The Akka Agentic AI Platform builds, runs, and governs…"; blog: delete Akka prices only (competitor prices stay); agentic-ai-frameworks = "The Akka Agentic AI Platform has four solutions. Akka Specify, Akka Optimize and Akka Verify each remove one named cost." + drop on-its-own + "Akka SDK:"; guides get the existing doc line + recount; Vercel/Orkes onto current compare template; lowering-the-cost-of-ai Table 2 header "Akka solution"; enablement SDK retitle "the component model"; sales/Gartner decks drop "never goes down"/"Banks running in production"; /efficiency: KEEP live version, do not publish repo b89420b.
- 2026-10-14 Wave 2 PUBLISHED (311da90): static counter values on overview/verify; tour total 55 from tour.js; reconstruct guide link; footer "SOC 3 Report"; 18 benchmark + 7 staging posts set to DRAFT (backups scratchpad/hs-out/wave2/), listing roots 301 to /blog (redirects.py); /get-started/learn samples -> doc.akka.io; 3 blog posts /customer-stories -> /customers. Not done: demo-tag posts (10 tagged, incl. introducing-akka-specify + webinar; PUBLISHING.md says retire = hide_from_listing, never unpublish) await Tyler; tour screenshots: ~60 of the tour images show the console status bar with the local path, retake needs the console; sitemap still lists redirected /customer-stories (old blog) and /get-started/build pages.
- 2026-10-14 Wave 4 PUBLISHED (0c6e66d): stories, comparisons (Orkes/Vercel ported via scratchpad cmp_port.py onto the Temporal shell), blog prices + frameworks + Table 2, guides/industry/risk-survey corpus 227/1,354/830, sales+Gartner decks. Guides "doc line" NOT added: no shared line exists (each On Akka. line is guide-specific) and P7 install line already gives every guide a developer path. bae-systems meta still says "never goes down".
- 2026-10-14: Tyler closed guides doc line, demo-tag posts, tour screenshots as non-concerns. bae-systems meta + case-study-rules Never Fail pillar fixed (0052693); enablement run-on-it/on-its-own sentences fixed (gitignored); stray HubSpot /C/Program Files/Git/ file + folders deleted. Sitemap: archiving /get-started (189649846906) and /get-started/build (190685001528) was BLOCKED by the auto-mode classifier; blog roots customer-stories/akka-blog-staging/akka-performance-benchmark stay in the sitemap unless the blogs are deleted (no sitemap flag on HubSpot blogs).
- 2026-10-14 later: /get-started + /get-started/build ARCHIVED (Tyler approved); staging blog + 8 posts DELETED (backups scratchpad/hs-out/staging-blog/); 34 old customer-story post URLs already 301 to story pages, Qvantel one -> /customers (ec6cbe2). Benchmarks: the 18 posts were a real Gatling library (Akka 2023.10), not junk. Tyler chose ONE formal /blog post: draft at blog-technical/posts/akka-performance-benchmarks.html (generator scratchpad bench_build.py from scratchpad/hs-out/wave2/benchmarks.json), header + lede are data-tyler-slot awaiting his words; then create the post in blog 162235293071, migrate.py, 301 the 18 old URLs + root to it, decide fate of the benchmark blog.
- 2026-10-14 final: Tyler dropped the benchmarks post ("it's not working"); local draft deleted, 18 benchmark posts archived and the akka-performance-benchmark blog DELETED (backups scratchpad/hs-out/wave2/post-*.json, benchmarks.json, blog-179908359701.json). /akka-performance-benchmark keeps its 301 to /blog. Remaining blogs: blog, customer-stories (35 drafts; old URLs 301 to story pages).
