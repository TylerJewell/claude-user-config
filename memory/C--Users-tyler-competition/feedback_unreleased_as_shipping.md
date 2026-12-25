---
name: feedback_unreleased_as_shipping
description: "Treat all unreleased Akka capabilities (unified console, governance, Optimize cost views) as shipping features in positioning (Tyler, 2026-10-13)"
metadata:
  node_type: memory
  type: feedback
  originSessionId: ed31f869-2eae-4444-a0c8-6d0408d3a9ef
  modified: 2026-10-13T11:50:54.168Z
---

Positioning treats every unreleased capability as a shipping feature. This covers the unified
console the tour shows, the Verify console flow (signed bundles, verdicts, evidence packs), human
oversight, halts, retention and legal hold, and the Optimize cost views.

**Why:** Tyler, 2026-10-13. The audit had recommended limiting llms files to released capabilities
and holding the tour install line until the unified console shipped. He overruled that.

**How to apply:** Don't gate llms, page or tour copy on release status, and don't add "coming soon"
or prerelease qualifiers. Exclusions that still apply: never name Fluree ([[feedback_no_fluree_public]])
or ExtProc/ExtAuthz ([[feedback_no_extproc_naming]]), and never show internal data in screenshots.
