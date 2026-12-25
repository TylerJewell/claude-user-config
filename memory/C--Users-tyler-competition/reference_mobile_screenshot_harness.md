---
name: reference_mobile_screenshot_harness
description: "How to visually audit a sales-presentation slide's mobile rendering with headless Edge screenshots"
metadata: 
  node_type: memory
  type: reference
  originSessionId: 3244c046-de4b-48fb-8339-1be3566788d4
  modified: 2026-07-19T13:43:43.220Z
---

To audit a `sales-presentation` slide's mobile layout visually (not just by reading CSS), render an isolated harness and screenshot it with headless Edge:

1. Build a harness HTML in the scratchpad that inlines `shell/shared.css` + the slide's `slide.css`, then the slide's `slide.html`, with `<meta name=viewport content="width=390">` and `body{width:390px}`.
2. **Force the revealed end-state.** Slides start elements at `opacity:0` and reveal them via JS-added `.visible` classes / scroll-progress; the static harness runs no JS, so content looks blank/missing (misleading). Add `.visible` to `.spec-flow`/`.spec-loop`-type reveal roots in the HTML AND an override block: `*{opacity:1!important;transform:none!important;animation:none!important}` plus `stroke-dashoffset:0!important` for animated SVG paths.
3. Screenshot: `msedge.exe --headless=new --disable-gpu --hide-scrollbars --window-size=390,2400 --screenshot=out.png "file:///C:/.../harness.html"`. Edge is at `C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe`. Use a Windows `file:///C:/...` URI (a git-bash `/c/...` path fails), and pass Windows paths (`C:/...`) to Python, not `/c/...`.
4. Read the PNG, fix, regenerate harness, repeat. Add temporary `outline` colors per element to debug box positions. Also check 360px.

Mobile diagram approach Tyler wants (learned iterating on `sp-02-specs` spec-flow and `sp-03-weeks` architecture): do NOT scale a diagram tiny-but-faithful, and do NOT blindly stack boxes losing the flow. Redraw a mobile-only HTML variant (Recipe 2b) that preserves the flow direction — parallel input tracks stay side-by-side in a grid, converging downward with `↓` connectors; SVGs whose text overflows fixed boxes get hidden ≤820px and replaced by readable stacked cards. Keep the variant adjacent to the SVG with a keep-in-sync comment. Related: [[feedback_deck_precommit_cleanup]].
