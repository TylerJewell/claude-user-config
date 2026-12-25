---
name: project_cli_carries_instructions
description: Akka plugin station instructions move from ai-marketplace into the akka CLI (akka/cli #363, #364; ai-marketplace draft #57); stubs merge only after a CLI release carries akka/cli #377 (2026-12-09)
metadata:
  type: project
---

On 2026-12-07 Tyler approved moving the Akka plugin's station instructions (command bodies, templates, diagram_check.py) from akka/ai-marketplace into the akka CLI binary.

- akka/cli #363 adds the content under internal/sdd/instructions/; #364 (stacked on it) adds `akka specify instructions <name>`, the `akka_sdd_instructions` MCP tool, and init/refresh from the build. Reviewer: Magnus.
- ai-marketplace #57 (draft, Enno) turns 23 commands into stubs; setup stays complete; README section "Where the instructions live" carries Tyler's list of when the marketplace still has to change.
- **Release order:** #363 and #364 shipped in CLI 3.0.87 (2026-12-09). Robert's marketplace #53 (discover mock marks) merged after the copy was taken, so Tyler decided on 2026-12-09 that #57 waits for akka/cli #377, which ports #53, and a CLI release with it (3.0.88+). Then merge #57, and Enno cuts the release and moves `stable`. #57 is draft, its merge with main pushed (382a642).
- When #57 merges, `plugins/akka/cli-version` must name the CLI release that carries #377, or #55's check fails on the stubs' `akka specify instructions`.
- Any later marketplace change to a command body must also be ported to internal/sdd/instructions/commands/ before #57 merges.
- Instruction text is now edited in akka/cli, not the marketplace.

**Why:** the marketplace released `stable` v2.10.0 naming CLI commands 3.0.86 lacks. Marketplace #55 (Enno merged it 2026-12-09) adds a CI check of every CLI command the plugin names against the released CLI pinned in `plugins/akka/cli-version` (3.0.86 at merge).

**How to apply:** route instruction-text changes to akka/cli. Keep setup.md identical in both repos. The study is in _internal/cli-marketplace-2026-12/. Related: [[feedback_cli_pr_reviewer]].
