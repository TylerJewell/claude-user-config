---
name: feedback_no_answer_key
description: "Never call the original system an \"answer key\" or \"testbed\"; say Akka uses the original system to ensure conformity and to guarantee correctness"
metadata:
  node_type: memory
  type: feedback
  originSessionId: a959bed6-cd77-4cde-ac23-38374b7e59e2
  modified: 2026-12-05T20:30:31.261Z
---

Never describe the original system as "the answer key" or "a testbed and answer key". Tyler's wording: "We use the
original system to ensure conformity and to guarantee correctness."

**Why:** On 2026-12-05 Tyler said people do not understand "answer key". It came up in the platform overview
storyboard.

**How to apply:** use the wording above in new decks, films and articles. As of 2026-12-05 these still say "answer
key" and need Tyler's go-ahead to change, because they are published or staged:
- the IdeAItion four-minute film, line b26, on the akka.io home page;
- the ROI film, line 9.2.3, at akka.io/roi;
- the first modernize film (website/demo/modernize, lines 4.1 and 6.3);
- the modernize-console v1 headline 12;
- the economics article's figure 24, staged at the password-gated blog preview.

Related: [[project_economics_of_modernization]], [[feedback_platform_overview_scope]].

The original system does no testing (Tyler, 2026-12-06). Never write "the original system tests every answer".
Akka Specify executes parity and conformity checks by comparing the old and new systems. Tyler's "magic sauce" for
Specify: it anchors every system on plain-spoken probes, specifications and exit conditions, which lets anyone
contribute; "records what the system does" undersells it.
