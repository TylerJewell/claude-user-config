---
name: akka-demo-skill-development
description: Building /akka:demo skill for generating personalized sales presentations from Akka projects
type: project
originSessionId: 2e37fe5b-0451-4e64-b264-4b795b14a425
---
Building a new `/akka:demo` Akka Specify plugin skill that generates personalized sales presentations.

**Why:** Sales team needs to show POC demos embedded in the Akka story presentation, with architecture exploration, live app, and code walkthroughs. Competitors (Lovable, Replit) can't show production-grade distributed systems.

**How to apply:**
- The skill definition lives at `preso/commands/demo.md` in the competitive repo (for prototyping). Will be PR'd to the Akka plugin marketplace.
- Integration follows `preso/integration-recipe.md` strictly — floating nav and top nav bar approaches FAILED. Use sidebar flex layout, sticky wrapper at top:0, 200vh wrapper height.
- Sample project for testing: `samples/social-proofing-agent/` (cloned from aklikic/social-proofing-agent)
- Working integration test file: `preso/akka-sales-integrated.html`
- Diagram rendering approach: pure HTML/CSS + SVG for connector lines, NO mermaid.js runtime dependency
- Sequence diagrams: SVG lifelines, dynamic column width, 10-11px fonts
- Component graph: layered bands with SVG tree connectors, auto-measured source widths

## Template System (completed, tested, passing)

Assembly is template-based — Claude reads 4 template files and does string substitution. No Node.js/runtime dependency.

**Template files in `preso/templates/`:**
- `base.html` — copy of `akka-sales-presentation.html` with 5 insertion markers
- `demo.css` — all `#demo-section`-scoped CSS
- `demo.js` — tab switching, SVG connectors, sequence diagram, keyboard nav; reads `window.DEMO_SEQUENCE_DATA`
- `demo.html` — demo section HTML with `{{PLACEHOLDER}}` markers (NO comment block at top — breaks when COMPONENTS_TABLE_HTML contains `-->`)

**Python assembler:** `preso/assemble-demo.py` — one-shot script for social-proofing-agent. Output: `samples/social-proofing-agent/demo-presentation.html`.

**Known bugs fixed this session:**
1. s5 "describe what you want" right-column cards not appearing on scroll-down → fixed by adding progress-based reveal (35%/65%) alongside animation triggers in `base.html`
2. Resilience iframe path wrong when output lives at `samples/*/` → fixed in assembler with `output.replace('src="resilience/resilience.html"', 'src="../../preso/resilience/resilience.html"')`
3. Architecture tab showing raw text dump (component table, repo URL, JSON) → root cause: `{{COMPONENTS_TABLE_HTML}}` was inside an HTML comment block; the table HTML contains `-->` which closed the comment early. Fixed by removing the comment block from `demo.html`.

## All four modes complete and tested

| Mode | Flag | Output file | Notes |
|------|------|-------------|-------|
| live | `--mode live` | `demo-presentation.html` | Live iframe to running service |
| overview | `--mode overview` | `demo-presentation-overview.html` | Sales deck only, no presenter, no demo section |
| shareable | `--mode shareable` | `demo-presentation-shareable.html` | Static product cards instead of iframe |
| hands-on | `--mode hands-on` | `demo-presentation-hands-on.html` | Run-it-yourself guide in App tab, Tab 6 removed |

**Key bug fixed in hands-on mode:** Tab 6 removal used fragile nested-div regex which broke layout. Fixed by adding `<!-- TAB6-NAV-START/END -->` and `<!-- TAB6-PANEL-START/END -->` markers in `demo.html` and removing with `re.sub` on those markers.

## Next steps
- Commit the template system work
- Wire the actual `/akka:demo` skill (demo.md) to drive Claude through the same assembly steps dynamically instead of via the Python assembler
