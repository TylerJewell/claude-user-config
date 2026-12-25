---
name: project_idea_fleets
description: "Managing fleets of Specify ideas (2026-12-10): research and interface design at system, many-system and org scope; implementation out of scope"
metadata:
  node_type: memory
  type: project
  originSessionId: b3117b8a-0ab7-4078-84c9-5bbbf0909940
  modified: 2026-12-10T12:35:33.240Z
---

On 2026-12-10 Tyler, drawing on Uber's software factory article (Adam Huda, LinkedIn, 2026-12-09), said Specify needs structure for managing fleets of ideas: collect metadata from each executing idea and organize it so fleet managers can improve how Specify's factory runs, and so agents can read it to assist running ideas. He asked to research and design the interfaces for fleets across a single system, many systems, or an entire org, and to avoid implementation for now.

Folder: `competition/_internal/positioning/2026-12-idea-fleets/` (gitignored), `PLAN.md` lists the work: research F1 (internal inventory of idea records and current fleet views), F2 (fleet interface precedents), F3 (agent-readable context and factory tuning); then concept, design, stories and mocks to [[feedback_mock_standard]].

Direction, 2026-12-10 (later the same day): "fleets" is not a good term; use "My ideas" for what one person oversees and "the factory" for what runs ideas (provisional). Make the individual maximally productive first: stage 1 is one person, all their ideas across every project on their own machine, locally; stage 2 (team, org) is implications only. Concentrate decisions into a few high-level concepts (26 was too many). It dovetails with Olof's robert-mcp priority: a person's open work is their ideas plus their PRs and reviews, all client-driven with no central trust.

**How to apply:** keep it at the interface level; no storage, API or service design unless Tyler asks. Align with Olof's robert-mcp HQ review pool (akka/robert-mcp#3), which sends only metadata off the machine. Related: [[project_verify_hosted_services]], [[project_migration_router]].
