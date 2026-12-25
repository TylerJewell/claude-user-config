---
name: langchain-langgraph-durability-nuance
description: "When writing Akka competitive content vs LangChain, distinguish company/OSS/LangGraph and never claim LangGraph has no durable execution"
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 42b9d805-7ec7-451f-bb91-801bc99692fa
---

When positioning Akka against "LangChain," distinguish three things under one brand: **LangChain the company** (formerly LangChain Inc.) owns the open-source `langchain` framework, **LangGraph** + the commercial **LangGraph Platform**, and **LangSmith**. LangGraph **does** provide real durable execution — checkpointers persist graph state (in-memory / SQLite / Postgres) so graphs resume after failure, support human-in-the-loop pauses, and carry memory; LangGraph Platform adds a task queue, managed persistence, and durable background runs.

**Why:** Tyler caught that the LangChain battlecard's "LangChain provides none of it" was an overstatement — a technical buyer who knows LangGraph checkpointers would dismiss the entire card. Competitive briefs must be factually defensible or they backfire.

**Also (EU AI Act / LangSmith):** Do NOT claim "LangChain has no EU AI Act story." LangChain publishes guidance (langchain.com/blog/langsmith-langchain-oss-eu-ai-act) and **LangSmith** genuinely provides: Art. 12 tracing/logging, Art. 13 execution-graph transparency, Art. 10/15 evaluators (bias, toxicity, hallucination, PII leakage, prompt injection), Art. 14 human oversight via LangGraph `interrupt` + annotation queues, client-side PII masking of trace data, EU/BYOC/self-hosted residency, SOC 2 Type II. The accurate wedge is **observe-and-evaluate (LangSmith) vs. enforce-inline (Akka)**, plus the gaps LangChain's own blog leaves unaddressed: tamper-evident logging, pre-deployment risk classification, sign-off workflows, sealed audit artifact. When the topic is governance/EU AI Act, compare against **LangSmith** (the commercial product), not the OSS framework.

**LangChain product scope & verified facts (June 2026), so we don't get them wrong again:**
- Portfolio: `langchain` OSS framework (**v1.0 GA Oct 2025 — committed to no breaking changes until 2.0**, so do NOT call it "frequent breaking changes" anymore), **LangGraph** (durable orchestration, stable late 2025), **Deep Agents** (agent harness), **LangSmith** (the agent-engineering platform = observability + evals + **LangSmith Deployment**, formerly LangGraph Platform).
- Deployment/SLA: LangGraph Platform options = Self-Hosted Lite (free to 1M nodes), Cloud SaaS, **BYOC AWS-only**, Self-Hosted Enterprise. Publishes a **99.5% control-plane uptime SLA** (BYOC, quarterly, service credits) — NOT an application/agent availability SLA. (99.5% ≈ 43.8 hrs/yr downtime vs Akka 99.9999% ≈ 31 sec.)
- Pricing: Developer $0/5k base traces; Plus $39/seat/10k; $2.50/1k base, $5.00/1k extended; **compute metered separately** — $0.005/run, $0.0036/min, $0.05/fleet run, **$1.50/LCU**, sandboxes by resource.
- **Latency wedge (Tyler's framing):** LangGraph checkpoints state to an external DB on EVERY step → tens of ms, up to ~150ms as state grows, compounding across steps. Akka = embedded in-memory, active-active replicated, 4ms reads / <10ms writes.

**How to apply:** Never claim LangGraph has "no durability." The accurate, sharper wedge is: LangGraph offers *checkpoint-based persistence bolted to a store the customer operates* — NOT an infrastructure-grade durable execution substrate. Akka's real edge is the substrate guarantees: active-active HA/DR, sub-1-min RTO / zero-byte RPO, a vendor-owned 99.9999% SLA, and sub-10ms in-memory cluster-replicated state. Frame it as "a checkpoint you restore from (only as available/current as the Postgres behind it) vs. a runtime that never loses the state." Same caution applies to memory claims (LangGraph has store/checkpoint memory, external-DB-backed ~200ms — not "none"). Related: [[battlecards-refresh-2026-06]].
