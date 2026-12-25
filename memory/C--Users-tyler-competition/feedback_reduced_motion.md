---
name: reduced-motion-on-tylers-machine
description: "Tyler's system has prefers-reduced-motion enabled, so CSS animations guarded by @media (prefers-reduced-motion:reduce) won't play for him during review"
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 78210a98-21d0-45bc-baac-7f5f7f919e79
---

Tyler's machine has **reduced motion enabled** (Windows Settings → Accessibility → Visual effects → Animation effects off, and/or Edge reduce-motion). Any CSS animation wrapped in `@media (prefers-reduced-motion:reduce){ ... opacity:1;transform:none;transition:none }` will be **fully suppressed for him** — he'll report "nothing animates" even when the code is correct.

**Why:** We built the mega-menu staggered reveal (2026-07-07) and it looked dead on his screen purely because of a `prefers-reduced-motion` guard I added; removing the guard made it animate immediately.

**How to apply:** While iterating on animations with Tyler, keep the reduced-motion guard OFF so he can see the work (or have him toggle the OS setting on to preview). Re-add the guard before shipping to production — it's correct accessibility behavior, it just blocks his own preview. Debug "no animation" reports by checking for a reduced-motion media query FIRST before assuming a code bug.
