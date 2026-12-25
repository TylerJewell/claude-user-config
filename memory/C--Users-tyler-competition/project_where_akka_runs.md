---
name: project_where_akka_runs
description: "Where the platform runs, per Tyler 2026-12-06 - inside the customer's VPC on AWS, Azure, Google Cloud, Alibaba Cloud and T-Systems, their data centre, sovereign cloud, and an air-gapped version shipping late 2026"
metadata:
  node_type: memory
  type: project
  originSessionId: a959bed6-cd77-4cde-ac23-38374b7e59e2
  modified: 2026-12-06T12:59:49.766Z
---

Tyler, 2026-12-06: the platform runs inside the customer's own VPC on every hyperscaler Akka supports, including
Alibaba Cloud and T-Systems (alongside AWS, Azure and Google Cloud), and in the customer's own data centre. There is
also a sovereign cloud, and a sovereign, air-gapped version that ships later in 2026.

This settles the Alibaba Cloud question that `website/demo/mock/scenes/6.4.js` left open ("awaits confirmation that
its support is public").

**Why:** Tyler asked that executive decks show what Akka is as a platform and where it runs, so buyers see it inside
their own environment.

**How to apply:** name all five providers when showing where Akka runs. Per [[feedback_unreleased_as_shipping]], the
air-gapped version is presented as available, with no release date in copy; tell Tyler when a deck does this. Used on
slide 8 of `_internal/positioning/2026-12-what-akka-enables`. Related: [[feedback_platform_overview_scope]].
