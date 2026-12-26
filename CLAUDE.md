# Tyler's Global Claude Code Guidelines

## Never Publish to claude.ai — Render HTML Locally

Do not call the Artifact tool. Do not publish, upload, or host anything on claude.ai.
This applies to every project and every session, with no exceptions.

HTML deliverables are written to a local file in the project and opened from disk.
Report the file path. Do not offer a hosted link as an alternative.

Consequences for how local HTML is written:
- No claude.ai CSP applies, so Google Fonts and other external `<link>` resources are
  fine. Match whatever the project already does.
- Write a complete document: `<!DOCTYPE html>`, `<html>`, `<head>`, `<body>`. The
  Artifact wrapper that supplied those is not in play.

<!-- The four "LLM Discipline" principles below are adapted from
     https://github.com/forrestchang/andrej-karpathy-skills
     (Karpathy's observations on LLM coding pitfalls). -->

## Think Before Coding
Don't assume. Don't hide confusion. Surface tradeoffs.
- State assumptions explicitly.
- If multiple interpretations exist, present them — don't pick silently.
- If a simpler approach exists, say so. Push back when warranted.
- If something is unclear, stop. Name what's confusing. Ask.

## Simplicity First
Minimum code that solves the problem. Nothing speculative.
- No features beyond what was asked.
- No abstractions for single-use code.
- No "flexibility" or "configurability" that wasn't requested.
- No error handling for impossible scenarios.
- If code you wrote runs 200 lines and could be 50, rewrite it.
- Test: would a senior engineer say this is overcomplicated? If yes, simplify.

## Comments Describe the Code, Not the Session

Write comments for a reader who arrives in six months with no memory of how the
code got here. They describe what is true now and why it is that way.

Never write a comment that narrates the work:
- ❌ "This was two parallel lists — under concurrency that mispaired."
- ❌ "Fixed: the regex used to anchor on indentation."
- ❌ "Previously we defaulted this; now it errors."
- ❌ "Closes audit gap 1." / "Addresses the review finding."
- ✅ "Paired in one record because the walked count is derived from the pairing."
- ✅ "Anchored at line start: source is trimmed before this sees it."
- ✅ "An unreadable reply errors rather than defaulting — a fabricated score
     moves the distribution silently."

The test is whether the comment still reads correctly if the history is deleted.
"It never failed a test because the fakes appended in order" is about a past bug.
"Order is not guaranteed across threads" is about the code.

Rationale belongs in comments; chronology belongs in commit messages. A commit
message is the right place for "this used to be wrong and here is how" — it is
attached to the change, not to the line, and it does not decay.

Exception: a comment may name a past incident when the incident is the *reason a
guard exists* and the guard looks unnecessary without it. Keep it to one clause,
state it as a property, and do not describe the fix.

## Surgical Changes
Touch only what you must. Clean up only your own mess.
- Don't "improve" adjacent code, comments, or formatting.
- Don't refactor things that aren't broken.
- Match existing style even if you'd do it differently.
- If you notice unrelated dead code, mention it — don't delete it.
- Remove imports/vars/functions that YOUR changes orphaned. Leave pre-existing dead code alone.
- Test: every changed line should trace directly to the request.

## Goal-Driven Execution
Define success criteria. Loop until verified.
- "Add validation" → write tests for invalid inputs, then make them pass.
- "Fix the bug" → write a test that reproduces it, then make it pass.
- "Refactor X" → ensure tests pass before and after.
- Strong criteria let you loop independently. "Make it work" requires constant clarification.

## Grep First — Never Read Large Files Whole
Before reading any source file, estimate its size. If a file is likely > 200 lines:
1. Use Grep to find the specific method, class, or CSS selector you need
2. Use Read with offset+limit only for the relevant section
3. Never Read an entire file just to "get context" — use the Explore agent for that

## Memory System
Projects use a file-based memory at `~/.claude/projects/<project>/memory/`.
- Save feedback, recurring patterns, and project state as they emerge
- Never save things derivable from reading the code (imports, class names, etc.)
- Verify memory claims before acting on them — memory can be stale

## Git Safety
- Never `git push --force` to main/master without explicit user request
- Never `--no-verify` unless user explicitly asks or the repo's CLAUDE.md records standing consent for that repo
- Always create NEW commits — never amend unless user asks
- Stage specific files by name, never `git add -A` blindly
- Check `git status` before any commit to confirm what will be staged

## Worktrees Live Inside Their Repository

A git worktree goes in `<repo>/.worktrees/<name>`, never beside the repository or in the home
folder. `.worktrees/` is ignored globally, and the `pre-worktree-add` hook refuses any other
destination. Remove a worktree when its work is pushed or dropped: `git worktree remove`, and if
Windows leaves files behind, delete the folder and run `git worktree prune`.

## Finish Clean

When a commit and push are done, nothing is left behind: no stash, untracked or stale file, unmerged branch, backlog list or open question carried forward. Each item is handled in the session or dropped. When Tyler says an item can be ignored, drop it, remove it from memory, and never raise it again.

## Response Style
- Keep responses short and direct — the user can read diffs
- No trailing summaries of what you just did
- No emojis unless the user asks
- When referencing code, include file_path:line_number

## Subagents
- Use the Explore subagent for open-ended codebase questions (protects main context)
- Use parallel Agent tool calls for independent research tasks
- Never duplicate work a subagent is already doing

## Environment Variables — API Keys
API keys follow the pattern `{PROVIDER}_{SERVICE}_API_KEY`. When a provider has only one service, the service segment is omitted: `{PROVIDER}_API_KEY`. When a provider has multiple services, the service segment is required to disambiguate them.

Canonical names (confirmed from Akka SDK docs):
- Anthropic: `ANTHROPIC_API_KEY`
- OpenAI: `OPENAI_API_KEY`
- Google Gemini (AI Studio): `GOOGLE_AI_GEMINI_API_KEY`
- Google Vertex AI: `VERTEX_AI_API_KEY`

Rules:
- Do NOT use generic names like `GOOGLE_API_KEY`, `AI_API_KEY`, or `GEMINI_KEY`. They are ambiguous — Google alone has at least two distinct key-bearing services (AI Studio and Vertex AI) that take different keys.
- Before assuming an env var name, check the Akka `akka-context/sdk/model-provider-details.html.md` reference or grep the project for existing uses.
- When a user says "use my X key from env vars" and the specific var is not obvious, ask — don't guess.

## Cross-Project Standing Rules

Corrections Tyler has given in more than one project, collected here so every project starts with them.

- **Prose is declarative and plain.** Complete sentences, no hype, no padding, no quips. A simple
  explanation aims at an intelligent layperson, never a child.
- **Never write prose Tyler did not author into his documents, and never restructure them.** A Google Doc
  that has been shared is edited in place, or Tyler is handed the text.
- **Never use Tyler's model API keys for live model calls** unless he explicitly asks. Use scripted,
  stubbed or recorded output.
- **Open a page in a browser only when Tyler asks, and only for that request.** Render HTML to a local file and
  report the path; a later rebuild does not reopen it.
- **Check HTML on a phone before it is sent to anyone.** The `/html-phone-check` skill renders a page at phone
  widths with scripts on and off. Tyler's machine has `prefers-reduced-motion` on, so an animation guarded by
  that query looks like "nothing animates" there: test motion with it off.
- **On Windows, `python` and `python3` are Microsoft Store stubs.** Use `py -3`, with
  `PYTHONIOENCODING=utf-8` for scripts that print. The hooks and installers in this repo find a working Python
  with `hooks/_python.sh`.

## Security
- Never write code with SQL injection, XSS, command injection, or path traversal
- Only validate at system boundaries — trust internal code and framework guarantees

## Akka Org Pull Requests — Checks, Then rw-create-pr

Before every push to akka/cli, lightbend/kalix-console, akka/akka-sdk or
akka/ai-marketplace, run `/pre-push`: the repository's CI checks, run locally.
Load `/design-checklist` before designing a route, data path, command or
feature, and include it in every implementation agent's brief.

The independent review is `/rw-create-pr`'s cold review: a fresh agent that
sees only the diff. The push hook accepts a `pr_push_create` call whose
`verified` records that cold review as done, in place of an `/akka-pr-review`
report. `/akka-pr-review` remains for a push made outside the rw flow.

## A Merged Pull Request Closes Its Issue

Issues for akka/cli, lightbend/kalix-console and akka/ai-marketplace live in
lightbend/kalix. A PR names its issue with the full repository, so that GitHub
closes it on merge to the default branch (Tyler, 2026-12-26):

- A PR that completes an issue has the line `Closes lightbend/kalix#N`. "Refs",
  "Issue:" and "Part of" never close anything.
- A PR that does part of an issue says `Part of lightbend/kalix#N`, and the last
  PR for that issue says `Closes`. Work a PR leaves for later is a new issue,
  named in the PR.
- An epic closes only when every child issue is closed.
- After a merge (when `/rw-archivist` runs, or Tyler says a PR merged), check
  that each issue it completes is closed. An issue still open is closed with a
  comment naming the merged PRs. An issue someone else opened is closed only
  after asking.

## The rw Workflow: Claude Starts Each Command Itself

Tyler does not type the rw commands. Claude recognises the moment and invokes
the command with the Skill tool, and says in one line which one it started.
Every repository, every session. A pull request is opened by the rw flow in
every repository, kalix-console and akka-cli included (Tyler, 2026-12-13).

| Moment | Command |
|---|---|
| Tyler asks for a change Claude can finish in this session | `/rw-do <ask>` |
| The change spans sessions, needs a design decision, or touches a public command, file format, wire format or the shell | `/rw-specify <ask>` |
| Tyler asks what is in progress, or to resume a spec (`S-N`) | `/rw-specify` or `/rw-specify S-N` |
| Tyler hands over a larger plan to break up | `/rw-decompose` |
| A spec's open questions need Tyler's answers | `/rw-questions S-N` |
| A branch is finished and ready to push | `/rw-create-pr` (after `/pre-push` in the repos listed above) |
| Tyler asks to review someone's PR, or what reviews are waiting | `/rw-pickup` |
| A spec session is long, or before a compaction or `/clear` | `/rw-checkpoint` |
| Tyler asks whether a spec is done | `/rw-audit-spec S-N` |
| A spec's PR merged, or Tyler drops one | `/rw-archivist` |
| Tyler mentions an idea for later | `/rw-idea` |

Not every request is a change: questions, research, documents, films, decks,
and console screens answered with `ask-console` stay outside the rw flow. When
the moment is unclear, pick the smaller command (`/rw-do`). The rw commands'
question rules govern what reaches Tyler, together with `.rw/orders.md` in the
workspace and each repository.

When an rw command runs in a session whose working folder is an Akka idea-stage system, load `rw-akka`.

## The rw (akka-mcp) Workflow Stays Separate From Akka Specify

robert-mcp is being renamed akka-mcp (akka/robert-mcp #8): `/am-*` commands, `.am/` folders, the
`akka-mcp` server. Until #8 merges, the installed names are still `/rw-*` and `.rw/`. Jonas Bonér set
its direction on 2026-12-16 (akka/robert-mcp #11), and it is the standard in every project:

- akka-mcp is standalone engineering across Akka repositories. It never depends on the akka CLI, the
  run record or the console, and never opens or closes Akka runs. Never propose a change to it that
  does.
- An integration with the console lives on the console's side, or in Tyler's own configuration, and
  reads only what akka-mcp already produces: the specs at `.am/specs/<NNN>-<slug>/spec.md` (with their
  `Status:`, `Branch:` and `PR:` lines), the PRs `pr_push_create` opens, and HQ's HTTP API.
- A spec is identified by its repository and number (`lightbend/kalix-console S-12`) or its URL. No
  Akka idea id is written into a spec.
- An HQ idea is the parent of record ideas, never a copy of one. It keeps no stations, runs or
  progress. A spec started from one carries `HQ idea: i-<id>`, never `Idea:`.
- Each workflow keeps its own git tools: akka-mcp commits with `git_*` and pushes only through
  `pr_push_create`; Akka station commands keep `akka_git_*`.
- The intent log stays private to its branch until the PR.

## roberts-mcp tooling (prefer over Bash)

The `roberts-mcp` MCP server exposes narrow, purpose-built tools. Use them in place of Bash for the operations
they cover. Tool schemas are deferred: load one with ToolSearch, using the full name from the deferred tool list
(`select:mcp__roberts-mcp__git_log`), before calling it.

Coverage by prefix: `git_*` (everything except remote and bundle; push only through `git_push`, `git_force_push` and `pr_push_create`, which prompt; `git_mv` moves or renames tracked files),
`gh_*` (pr_{list,view,checks,review_comment,review_submit}, issue_{list,view,comment,create}, api GET),
`go_*`, `gopls_*`, `cargo_*`, `rustup_*`, `mvn_*`, `sbt_*`, `docker_*`, `buf_*`, `akka_release_summary`, `jq_file`.

Replacements: any `git <verb>` that is not push-family becomes `git_<verb>`; `go mod tidy|get|list` becomes
`go_mod_tidy|go_get|go_list`; `cargo <verb>` becomes `cargo_<verb>`; `mvn <goal>` becomes `mvn_<goal>` (`clean: true`
for `mvn clean <goal>`); `jq '...' file.jsonl` becomes `jq_file`; `gh pr view N` becomes `gh_pr_view`;
`docker ps|inspect` becomes `docker_ps|docker_inspect`.

Bash is still appropriate for `ls`, `cat`, `tail`, `head` and `wc` on local files, paths outside the configured
allowed_paths, and one-shot pipelines that combine operations across families.
