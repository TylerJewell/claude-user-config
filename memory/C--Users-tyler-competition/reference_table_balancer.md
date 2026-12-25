---
name: reference_table_balancer
description: "scratchpad/balance-rtbl.js sizes .rtbl columns from rendered content; run it from scratchpad/, and prose tables opt out with data-balance=\"off\""
metadata: 
  node_type: memory
  type: reference
  originSessionId: 74cf9214-1177-4ca9-8717-ffa668aff317
  modified: 2026-09-04T13:00:01.667Z
---

`scratchpad/balance-rtbl.js` measures every `.rtbl` column and writes a `<colgroup>`
plus a `--ind` left indent, so each column's text sits centred in its own width.
`tools/blog-technical/table_balance.py` does the equivalent for prose tables and
returns early on anything carrying a colgroup.

**How to apply:**
- Run it from `scratchpad/` — puppeteer is installed in `scratchpad/node_modules`,
  not at the repo root, so `node balance-rtbl.js` fails from anywhere else.
- It takes a target path: `node balance-rtbl.js ../blog-technical/<post>.html`.
  With no argument it defaults to the 65-ports post.
- A page it balances needs the rule that consumes the indent:
  `.rtbl[style*="--ind"] thead th, ... {padding-left:calc(12px + var(--ind,0px))}`.
  Without it the colgroup lands but the columns still sit against their left edge.
- A table of label-plus-statement rows takes `data-balance="off"` on its
  `<figure class="tbl">` and keeps a hand-set colgroup. A column of wrapping prose
  has no natural width to measure, so balancing it never settles.

**Two other things about `.rtbl` that are easy to get wrong.** Cells default to
`white-space:nowrap` in a mono face, which suits a numeric table; a cell carrying
a sentence needs `class="prop"` or the table overflows. And a `.wide` block must
be a sibling of `div.body col`, never a child — nested, the theme applies a
negative margin and the figure lands 28px left of where the published posts put it.

Related: [[project_ai_cost_article]].
