---
name: reference_safr
description: SAFR agentic-finance governance framework — what it is and how Akka maps to it
metadata: 
  node_type: memory
  type: reference
  originSessionId: 6a2147ee-9800-4c85-a199-2fa115930401
---

**SAFR = Safeguards for Agentic Finance at Runtime** — industry reference model (white paper v1.0, July 2026) for governing AI agents at the moment they act, in financial services. Developed with the Monetary Authority of Singapore's Project MindForge + BuildFin.ai; aligned to NIST AI RMF and IMDA MGF. Can be cited publicly. Canonical URL: https://www.mas.gov.sg/-/media/mas-media-library/development/fintech/ai-safr/safr.pdf (wired into the FS page). PDFs also in `C:\Users\tyler\Downloads\SAFR*.pdf`.

SAFR = a governance checkpoint between every agent decision and its execution. Four runtime components + a "Governance Envelope" — each maps to a capability **embedded and native within the Akka Agentic AI Platform** (per Tyler: no bolt-on, no 3rd-party product):
- Governance Envelope (action + trace, authenticated) → durable execution + event-sourced journal
- Agent Identity (verified vs registry) → addressable components + ACLs + JWT
- Controls Repository (mandates/rulebook, capability-based) → state entities hold mandate
- Disposition Engine (Deny/Escalate/Auto-Execute/Observe, per action) → Workflows + declarative effects; HITL via pause/timers
- Audit Log (immutable, tamper-evident) → Event Sourcing

Used as the FS-differentiator on the financial-services industry page. See [[project_industry_pages]] and [[reference_ai_regulatory_corpus]].
