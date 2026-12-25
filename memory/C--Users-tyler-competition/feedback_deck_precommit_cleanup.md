---
name: feedback_deck_precommit_cleanup
description: Required numbering/orphan cleanup before committing or pushing any sales-presentation deck
metadata: 
  node_type: memory
  type: feedback
  originSessionId: e9957b55-1d49-4f07-ba55-b7d0f8dc8932
  modified: 2026-07-19T12:27:34.927Z
---

Before committing AND pushing any change to a presentation deck in `sales-presentation/` (and the same discipline for `gartner-presentation/`, `dev-presentation/`), run this preflight cleanup — it is REQUIRED, not optional:

1. **Sequential numbering** — within each deck's registry order, slide folders must be gapless: overview `00…N`, specify `sp-00…sp-N`, token-shredder `ts-00…ts-N`. No skipped numbers, no leftover `NNb` inserts.
2. **Consistency** — each slide folder's `meta.json` `id` matches its folder basename; the registry entry's `id` and `folder` both match too.
3. **No orphans** — any folder in `slides/` not referenced by a registry must be deleted (or added to a registry). Renumbering to close a gap left by a removed slide is part of this.
4. **Regenerate all affected decks** with the correct `--registry` + `--nav` (overview = default; specify = `specify-registry.json` + `nav-specify.js`; token-shredder = `token-shredder-6-registry.json` + `nav-shredder6.js`) and confirm expected slide counts + zero build warnings.
5. **Mobile design audit** — run a dedicated auditor agent over every regenerated deck checking for content cut off / clipped / overflowing at mobile viewport widths (~375–430px) and small tablet. Token-shredder had several slides cut off on mobile. Fix before commit.
6. **Update `builder/image-registry.json`** `used_in` values if any slide ids changed (documentation-only, not read by build, but keep correct).

**Why:** Removing/adding slides leaves gaps, orphaned folders, and stale `meta`/registry ids that quietly rot the decks and make future edits error-prone. Tyler wants decks committed in a clean, sequentially-numbered state every time.

**How to apply:** After any slide add/remove/reorder, do the full preflight above before `git add`/commit/push — don't commit a deck mid-restructure. The checklist is also documented in `sales-presentation/README.md`. Related: [[project_two_bucket_repositioning]].
