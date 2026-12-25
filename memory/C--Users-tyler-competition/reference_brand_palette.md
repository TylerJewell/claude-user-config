---
name: reference_brand_palette
description: Official Akka brand color palette with hex values and the meaning/role of each color
metadata: 
  node_type: memory
  type: reference
  originSessionId: bedd02ee-e21d-4009-9a22-e84b36fa1035
  modified: 2026-07-18T16:36:37.898Z
---

Canonical Akka color palette. Use these exact hex values in decks, website, and
collateral; do not invent off-brand shades. Each color has a defined role — match
the role, not just the hue.

| Color | Hex | Role |
|---|---|---|
| Black | `#000000` | Primary background |
| Medium Black | `#141414` | Background for tables and called-out content boxes |
| White | `#F1F1F1` | Primary text — body copy and headlines |
| Spark Yellow | `#FFCE4A` | Primary accent; often used in subheadlines |
| River Blue | `#00DBDD` | Primary hyperlink / interactive color (links, CTAs, hover states) |
| Fire Red | `#FF5400` | Signifies a negative idea or bad outcome |
| Electric Green | `#72D35B` | Signifies a positive idea or good outcome |
| Soft Grey | `#A6A6A6` | Subtext that still needs to read easily |
| Medium Grey | `#4E4E4E` | Very minor points only — source material, footnotes |

**Watch-outs:**
- `#4E4E4E` on black is ~2.3:1 contrast — legible only for genuinely minor text.
  Do NOT use it for table headers, titles, or captions that must be read; use Soft
  Grey `#A6A6A6` for those.
- The overview deck (`akka-overview`) already uses `#FFCE4A`. The Verify page shipped
  with an off-brand palette (`--yellow:#F5C518`, `--blue:#4A9EFF`, `--white:#fff`,
  `--green:#28C840`); aligned to brand on 2026-07-18. Its `--dim` tier (used for some
  readable labels/headers) was kept at `#888` rather than `#4E4E4E` to avoid a
  readability regression — a clean fix would reassign those elements to Soft Grey.
- CTAs and hyperlinks use River Blue `#00DBDD`, not a generic blue.

Related: [[feedback_marketing_copy_style]], [[project_v2_collateral_program]].
