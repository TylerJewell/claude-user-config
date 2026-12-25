---
name: feedback_akka_ai_harness_list
description: The akka.ai install playbook is the formal list of supported AI harnesses; every other surface follows it
metadata:
  node_type: memory
  type: feedback
  originSessionId: ed31f869-2eae-4444-a0c8-6d0408d3a9ef
  modified: 2026-10-13T11:39:50.468Z
---

akka.ai (source: `competition/akka-ai/llms.txt`) is the formal list of supported harnesses.

**Why:** Tyler, 2026-10-13. Several surfaces disagreed with it. akka.io/install listed Windsurf
and Kiro as tested, but the playbook marks Windsurf unsupported and omits Kiro. doc.akka.io said
agy replaced Gemini CLI. /get-started/build still taught Qodo.

**How to apply:** Any harness list on akka.io, in the llms files, in blog posts or in docs is taken
from the playbook's table. Don't add a harness the playbook doesn't list. When a surface
disagrees, the surface changes and the playbook stays.
