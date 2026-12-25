---
name: project_competitor_refresh_2026_10
description: "Comparison pages + battlecards re-researched 2026-10-26/27 (sourced, in _internal/comparison-research-2026-10); competitors now enforce inline, so the governance contrast moved to scope + named regulations"
metadata:
  node_type: memory
  type: project
  originSessionId: c821d8ee-a846-4faf-823d-fb80f73a09ec
  modified: 2026-10-27T10:28:47.484Z
---

On 2026-10-26/27 the 14 competitor comparison pages and battlecards were fact-checked against vendor
sources and republished (commit 57b1c3e). Research tables with source URLs, the drafting briefs, the
per-edit JSON (old/new/why/sources) and a review page are in
`_internal/comparison-research-2026-10/` (gitignored). The previous research date was 2026-07-26.

Finding that changes how governance copy is written: AWS (AgentCore Policy, temporal policies),
Google (Agent Gateway, Model Armor, semantic governance), Databricks (Unity Gateway policies),
Microsoft Foundry (guardrails preview, Control Plane stop), CrewAI (Agent Control Plane), Orkes
(Agent Guardrails), n8n (Guardrails node, tool approval), Pydantic AI (Harness guardrails), Vercel
(signed tool approvals, Gateway deny rules), NVIDIA (OpenShell) all block or pause before an action
runs. "Observe vs enforce" / "after the fact vs before the action" is no longer a true contrast.

**Why:** Tyler asked for a full refresh and approved it ("go") after reviewing the sourced diffs.

**How to apply:** In competitive copy, contrast on what still holds: the competitor's controls cover
only its own platform while Akka Verify applies any control to any AI system; no competitor maps
controls to named regulations (Akka: 241 regulations and frameworks); guaranteed enforcement with a
tamper-evident record. Every comparison governance section opens on "Apply any control to any AI
system." Open items Tyler left: Databricks "data platform vs agentic platform" thesis, Gemini product
naming (now "Gemini Enterprise Agent Platform"), Akka cards' "The runtime enforces every policy
inline…" wording, ~120 "Akka's" possessives in battlecards. Related: [[project_product_vs_offerings]],
[[feedback_public_comparison_language]], [[feedback_corpus_counts_live]].
