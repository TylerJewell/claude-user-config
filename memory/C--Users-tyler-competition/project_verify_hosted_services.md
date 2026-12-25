---
name: project_verify_hosted_services
description: "Hosted Akka Verify services: plan, epic #17772 and issues #17773-#17791; D1-D4 decided 2026-12-10; next is a hosted UX design with mocks, published as an epic for review"
metadata:
  node_type: memory
  type: project
  originSessionId: b3117b8a-0ab7-4078-84c9-5bbbf0909940
  modified: 2026-12-10T11:28:06.385Z
---

On 2026-12-07 Tyler asked for a plan, an epic and the issues for turning the local Verify implementation (akka/cli
companion packages `programs`, `policies`, `verdicts`, `compliance`, `human`) into Akka services in akka/akka-verify.

The plan is `ai-console/docs/plans/hosted-services/verify-services-plan.md`, with issue drafts in `verify-issues/`
beside it. Neither is committed to ai-console. Filed in lightbend/kalix because akka/akka-verify has issues off:
epic #17772, issues #17773-#17791 (drafts 01-19). They are not linked as sub-issues of the epic.

akka-verify authors: `aludwiko` wrote PRs #2 and #4 (corpus import, corpus browser and risk survey); `ennru` (Enno)
wrote #1, #3 and #5 (specs). The plan once called #4 "Enno's"; that is corrected.

Tyler decided D1-D4 on 2026-12-10, all as recommended: corpus in the PR #4 service in akka-verify; `programs` takes
over `SurveyEntity` and adds frozen answer-set versions; a Verify parent on akka-optimize's pattern with
`service-auth` as an artifact; hosted areas key on the system id in `.akka/system.yaml`. Plan §7 records them. The
authors have not agreed yet (D5). A comment asking them is drafted in the session scratchpad, not posted.

**Why:** Tyler did not want the comment posted or #17777 started yet. He wants a design recommendation for every
Verify feature as hosted, with all Verify mock screens updated to show the full hosted user experience, published as
an epic for review.

**How to apply:** that design package is in `competition/_internal/positioning/2026-12-verify-hosted-ux/` (gitignored),
following the migration package's shape ([[project_migration_observability]]). Where the epic and mocks are published
for reviewers is still open. Related: [[project_cli_carries_instructions]].

2026-12-11: Tyler decided the six design decisions in design.md section 9: D1 both consoles write; D2 the display name is captured from the login at write time and stored with every record, marked "as recorded", from the first hosted release (a contract change, not a follow-up); D3 Rehearsal chip plus a source label; D4 person's login plus `acted_by`; D5 CLI context name with host; D6 every page names its program, no silent default. Mock wave 1 (about 15 local-console screens plus a cloud-console shell probe) is being built in worktree `C:\Users\tyler\kc-verify-mocks` (ports 3171/3172) into the design folder's `mocks/`.

2026-12-11: Tyler agreed with `ennru` (comment on #17772): hosted Verify is one Akka service with a package per area, not five services. Epic #17772 (retitled "a hosted service") and #17773-#17791 were rewritten to match, and the epic now carries the six design decisions under "Hosted experience". No separate review epic: UX work becomes sub-issues of #17772 after the mocks are reviewed. The D1-D4 comment for `ennru` and `aludwiko` (copied to `_internal/positioning/2026-12-verify-hosted-ux/drafts/verify-epic-d1-d4.md`) is still unposted and names services; reword it for one service before posting.

Enno's own design is the draft specs in akka/akka-verify#5 (`compliance-tooling/specs/01`-`05`): one hosted service with its own browser UI, no local or console mode, and a different workflow (project, risk survey with preliminary results, control refinement, control verification). Issue lightbend/kalix#17852 (sub-issue of #17772, posted 2026-12-11 at Tyler's request) compares the two and asks Enno four questions: which workflow, what the first release owns, whether the service keeps its own UI, and whether the local console keeps a folder-backed mode.

Waiting (2026-12-12): Enno's answers on #17852; hold the D1-D4 comment until he answers. Mock wave 1 still awaits Tyler's review at `_internal/positioning/2026-12-verify-hosted-ux/mocks/index.html`.
