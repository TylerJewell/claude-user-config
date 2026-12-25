---
name: feedback_no_approval_claim
description: "Never position a capability as producing something \"the enterprise approves\" — every production system needs approval, so the claim is redundant (Tyler, 2026-12-06)"
metadata:
  node_type: memory
  type: feedback
  originSessionId: b3117b8a-0ab7-4078-84c9-5bbbf0909940
  modified: 2026-12-06T13:38:15.786Z
---

Never use "a system your enterprise approves", "approved for production", "approved by your own rules" or an
"Approve" stage as a differentiator. Tyler, 2026-12-06: "for anything to go into production, the enterprise must
approve, so that language is redundant."

**Why:** Approval is a precondition for everything in production, so it distinguishes nothing.

**How to apply:** State what is actually different: ready for production when built (resilience, scale and the
enterprise's policies come with it), nothing for engineering to rebuild, controls on what the AI does, inside the
customer's boundary. Facts about competitors' approval features (Lovable's publishing approval) may stay. Applied to
the sandbox vision pages in `_internal/positioning/2026-12-sandbox-vision/`. Related: [[feedback_impact_not_mechanism]],
[[feedback_exec_plain_cause_effect]].
