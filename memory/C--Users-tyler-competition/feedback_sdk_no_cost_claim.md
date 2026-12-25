---
name: feedback_sdk_no_cost_claim
description: "Never attribute a cost reduction to the Akka SDK — no \"removes/lowers/cuts infrastructure cost\" with the SDK as subject"
metadata:
  node_type: memory
  type: feedback
  originSessionId: e18cc3da-326f-4db8-9e89-803f8793386f
  modified: 2026-10-14T10:46:17.480Z
---

Never write that Akka SDK removes, lowers, or cuts infrastructure (or any) cost. Tyler 2026-10-14:
"the SDK itself cannot lower costs for users." He rejected both "Akka SDK removes infrastructure
cost." and "Akka SDK lowers infrastructure cost." and was frustrated it kept being proposed.

**Why:** An SDK is a programming model; it does not reduce a customer's spend by itself.

**How to apply:** Define Akka SDK by what it is (the approved definition: the component model for
building agentic systems, with the platform's runtime guaranteeing resilience and scalability).
Do not propose a cost-verb lead for the SDK in any surface, including llms-master's "The Efficiency
Each Solution Creates" section. Related: [[feedback_solutions_valued_through_platform]],
[[project_product_vs_offerings]].
