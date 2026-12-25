---
name: project_port_repos_private
description: SUPERSEDED 2026-09-03 — all 65 linked TylerJewell/*-akka port repos are now public and the 65-ports post is published
metadata: 
  node_type: memory
  type: project
  originSessionId: 74cf9214-1177-4ca9-8717-ffa668aff317
  modified: 2026-09-04T12:59:48.286Z
---

**This memory previously said the port repos were deliberately private. That is no
longer true.** On 2026-09-03 Tyler directed the 65-ports post to be published and
all repos made public, and both were done.

State as of 2026-09-03:
- `blog/we-ported-65-oss-projects` is PUBLISHED and public at
  `akka.io/blog/we-ported-65-oss-projects`, post id `221024185253`. No password.
- All 65 `TylerJewell/*-akka` repos linked from the appendix are PUBLIC and
  anonymously reachable. 55 were flipped that day; the 10 full implementations
  were already public. Each was scanned for committed `.env`, key, certificate
  and credential files at the repo root first; none flagged.
- The old password-gated copy still exists at
  `akka.io/blog-preview/we-ported-65-oss-projects` and can be deleted.

**How to apply:** do not raise the private-repo link gate again. If a future post
links into that set, verify with
`gh repo list TylerJewell --limit 200 --json name,visibility` rather than
assuming either state.

Two defects fixed in the same pass, worth not re-introducing: the appendix table
was generated before runs 59 and 61–65 landed and showed only 59 of 65 ports, and
the social card's "15 most-starred" was ranked over that same stale 59 (usememos
at 62,736 stars belongs at #7).

Related: [[reference_hubspot_port_rules]], [[project_ai_cost_article]].
