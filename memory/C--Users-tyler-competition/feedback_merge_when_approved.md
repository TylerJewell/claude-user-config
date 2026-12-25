---
name: feedback_merge_when_approved
description: "Standing authorization to merge Tyler's PRs as soon as they are approved and CI passes, respecting stated release order"
metadata:
  node_type: memory
  type: feedback
  originSessionId: b3117b8a-0ab7-4078-84c9-5bbbf0909940
  modified: 2026-12-10T14:15:48.916Z
---

Tyler, 2026-12-10: "Yes anytime there is approval go ahead and merge." Merge any of Tyler's PRs once it is approved and its CI passes, without asking first. Use squash with branch deletion, or `gh pr merge --auto --squash --delete-branch` when checks are still running or the branch must be updated first.

**Why:** he wants approved work to land without waiting on him.

**How to apply:** still hold a PR whose release order is stated (for example a console PR that needs an unreleased CLI, or a CLI PR that must follow a console PR), and say why it is held. Retarget stacked PRs to main before merging their base ([[feedback_retarget_before_merging_stack_base]]). An approval on an older commit still counts when later pushes only answer that reviewer's comments; if a reviewer asked for a second look, wait for it. Clean up the merged PR's worktree afterwards.
