---
name: feedback_no_extproc_naming
description: Never name ExtProc or ExtAuthz in Akka docs or marketing; say a proxy consults the gateway router
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 3ceaffc5-367a-45f7-91d7-323ec5bba609
  modified: 2026-08-29T14:46:08.044Z
---

The callout contracts the Akka AI Gateway Router implements are never named in documentation or
marketing copy. Do not write `ExtProc`, `ExtAuthz`, `ext_proc`, `ext_authz`, or the Envoy service
names behind them in a capabilities entry, a page, a deck, a battlecard, or a post.

**Why:** the contract name is an implementation detail of the proxy integration. A buyer reading
it learns nothing about what the router does, and it ties the public description to an Envoy
interface Akka does not own.

**How to apply:** state the relationship instead. A proxy consults the gateway router and applies
the decision it returns. The router is not in the data path. Naming agentgateway and Envoy AI
Gateway as the proxies is fine; naming their gRPC service contracts is not.

The merged public Inference docs in `akka/akka-sdk` #1805 already hold to this. Internal
`akka/nexus` sources use the names freely, so anything drafted from `gateway-router/README.md`
needs the terms stripped before it leaves engineering.

Related: [[feedback_public_comparison_language]], [[feedback_battlecard_style]],
[[feedback_marketing_copy_style]].
