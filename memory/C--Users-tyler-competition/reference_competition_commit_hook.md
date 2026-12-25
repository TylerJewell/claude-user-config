---
name: reference-competition-commit-hook
description: "In the competition repo the roberts-mcp git_commit tool times out, because the pre-commit hook runs build-all.py for about 46 seconds"
metadata:
  node_type: memory
  type: reference
  originSessionId: 83d29669-b5e4-419a-a49a-1dd9cc45eb4e
  modified: 2026-12-18T16:18:25.729Z
---

The competition repo's `.githooks/pre-commit` runs `py -3 build-all.py` (about 46 seconds, measured 2026-12-18), stages `comparisons/hubspot`, `case-studies/hubspot` and the generated decks, then runs the prose gate on staged `.html` and `.md` files. The roberts-mcp `git_commit` tool stops after 15 seconds, so the commit never lands and the files stay staged.

**How to apply:** Stage the files by name with `git_add`. Run `py -3 build-all.py` and compare `git status --short` before and after. When the build changes nothing, the hook adds nothing to the commit, so commit through Bash with `git commit -F <message file>` and a 300000 ms timeout. When the build does change generated files that belong to other uncommitted work, commit from a clean worktree instead, as [[project_ai_platform_definition_slide]] describes. The prose gate skips `akka-ai/*` and checks `tools/**/*.md` in the `web` context, so run `py -3 tools/auditors/voice/audit.py --context web <file>` on an edited Markdown file first. Related: [[feedback_voice_gate_bypass]], [[feedback_deck_precommit_cleanup]].
