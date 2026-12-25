---
name: reference-roberts-mcp-reconnect
description: "When ToolSearch finds no pr_push_create, git_push or intent_note, the roberts-mcp process is older than its binary; Tyler reconnects it with /mcp"
metadata:
  node_type: memory
  type: reference
  originSessionId: 83d29669-b5e4-419a-a49a-1dd9cc45eb4e
  modified: 2026-12-18T21:07:20.987Z
---

A long-lived session can hold a `roberts-mcp` process that started before the binary
(`C:\Users\tyler\go\bin\roberts-mcp.exe`) was rebuilt. The newer tools (`pr_push_create`, `git_push`,
`git_force_push`, `intent_note`, `intent_log_read`, `hq_*`) are then absent from the deferred tool list, and
`ToolSearch` returns nothing for them. Seen 2026-12-18: process started 2026-12-12, binary rebuilt 2026-12-13.

**How to apply:** compare the process start time with the binary's modified time. If the process is older, ask
Tyler to reconnect with `/mcp`; the tools appear as soon as he does. Do not push through Bash in the meantime.
Prepare the branches, checks reports and PR fields while waiting.
