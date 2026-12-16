---
name: rw-akka
description: Record rw work as Akka ideas with runs, so the Akka local console and Glance show it. Load beside any rw command run in a session whose working folder is an Akka idea-stage system (ai-console). Read it with the rw command; it does not change what the command does.
---

# rw work recorded as Akka ideas

Each rw spec and each rw-do task is one idea in ai-console's record, and each rw step opens and
closes one run on it. The design is `ai-console/docs/plans/rw-akka-bridge/design.md`. The record
has no field for a command from another workflow; akka/robert-mcp#9 tracks aligning rw with Akka
Specify, and until then a run carries the station's own `/akka:*` command.

The record never stops or changes rw work. Any failure below means "this step is not recorded",
said in one line, and the rw step goes on.

## Where it applies

Every rw command run from an ai-console session, for ai-console and every repository nested in it
(kalix-console, akka-cli and the rest). Not for `/rw-idea`, `/rw-pickup`, or existing and archived
specs. Nothing about the record is written into the target repository.

## Calls

Use the akka MCP tools when present, else the CLI
`C:\Users\tyler\ai-console\akka-cli\.worktrees\glance-local-test\build\akka.exe`. From the Bash
tool, prefix every CLI call with `MSYS_NO_PATHCONV=1`, or Git Bash rewrites `/akka:tasks` into a
Windows path. Every call uses `--dir C:\Users\tyler\ai-console` and names the idea with `--idea`.

## Find or create the idea

- Title: `<repo> S-<N>: <spec title>` for a spec, `<repo> do-<slug>: <ask in a few words>` for an
  rw-do task. `<repo>` is the target repository's folder name (`ai-console` for ai-console itself).
- Find: `GET http://127.0.0.1:9889/api/companion/specify/ai-console/ideas` and match the title
  prefix `<repo> S-<N>:` or `<repo> do-<slug>:`. The id is whatever the record gave it; never
  build or parse one. No spec is linked.
- Create, when none matches:
  `POST http://127.0.0.1:9889/api/companion/specify/ai-console/ideas` with JSON
  `{"words": <the spec's first paragraph or the rw-do ask>, "title": <title>, "lane": "akka", "track": "ideation", "scan": "skipped"}`.
  The answer's `idea.id` is the id. Words hold no secrets, prompts or transcripts.
- Companion down: the step goes on unrecorded.

## Which station each step opens

| rw step | station | command | outputs at close |
|---|---|---|---|
| `/rw-specify` authoring the spec | specify | `/akka:specify` | `spec.md` |
| `/rw-questions` | clarify | `/akka:clarify` | |
| `/rw-plan` | plan | `/akka:plan` | `plan.md` |
| `/rw-tasks` | tasks | `/akka:tasks` | `tasks.md` |
| `/rw-do` | tasks | `/akka:tasks` | (one run from branch to PR) |
| `/rw-implement` | implement | `/akka:implement` | `--task` the rw task id when there is one |
| `/rw-create-pr` | review | `/akka:review` | closes `ok` when the PR is opened |
| `/rw-archivist` after the merge | ship | `/akka:ship` | opens and closes at once, `ok` |

`/rw-specify` runs the pipeline: open and close one run per stage as it passes. `/rw-review`,
`/rw-cold`, `/rw-audit-spec` and `/rw-checkpoint` open no run.

`args` is the rw command, the target repository and the branch:
`/rw-do kalix-console do-glance-runs`, `/rw-plan akka-cli s12-run-close-usage`.

Outputs are paths relative to ai-console, such as
`kalix-console/.rw/specs/012-glance-laptop-runs/plan.md`. Files in a nested repository are kept.

## Open

1. Read the idea: `akka specify idea show <id> --json`. Close any open laptop run on it with
   `--outcome stopped --error "the session ended without closing the run"`.
2. `akka specify run start --idea <id> --station <station> --command <command> --args "<args>" --harness claude-code --json`.
   Keep the run id. A refusal (`paused`, `limit`, `shipped`, `dropped`) is printed in one line
   and the step goes on unrecorded.

## Close

`akka specify run close --run <run> --outcome <outcome> [--file <path>]... [--task <id>]...`

- `ok` when the step finished.
- `failed` with `--error` rw's reason when the step failed.
- `waiting` when the session stops with questions left in the spec's `## Open questions`:
  `--question` is the first open question, with the count of the rest in its text, and no
  `--option`. The next run of the station supersedes it.
- `stopped` from `/rw-checkpoint`, which closes the open run before a `/clear`.

A question answered in the session (`AskUserQuestion`) leaves the run open; nothing is recorded.

Closing at plan or tasks reads the plan only from a linked spec. These ideas link none, so the
close records no plan snapshot and succeeds. After an `ok` close at tasks the idea waits on a tasks
approval in the console; that is expected, and rw has no approval to give.

ai-console stays in À la carte mode; Enforced mode refuses an rw-do idea's first run at tasks.
