---
name: feedback_mock_standard
description: "Product screen mocks are full local-console pages in the console's own style, with pink highlights that describe what each new part does"
metadata:
  node_type: memory
  type: feedback
  originSessionId: b3117b8a-0ab7-4078-84c9-5bbbf0909940
  modified: 2026-12-10T12:10:14.857Z
---

Every product screen mock (migration, Verify, any console feature) is a full local console page: the real shell, left nav, top bar and page chrome, captured from the running console and edited, never a hand-drawn approximation. Each new or changed part carries a pink highlight (dashed outline `#ff2bd6`, label on a `#ff2bd6` tab) whose label describes the capability and what it does, for example "Stage history: every stage change with who recorded it and the evidence at that moment", never a bare tag like "New page". Labels wrap rather than truncate. A clean copy without highlights is produced beside each marked one.

**Why:** Tyler, 2026-12-10, when asking for the phased migration stories and mocks: "All mocks need to be in our style, in full local console experience, and with pink highlights describing each capability and what it does."

**How to apply:** brief every mock-building agent with this standard. The 2026-12-08 migration mocks (`_internal/positioning/2026-12-migration-observability/mocks/`) show the method: fragments injected into the live local console by a Playwright spec, then the DOM saved. Related: [[project_migration_observability]], [[project_verify_hosted_services]].
