# Repo resolution — where every stage reads and writes

Resolve these before touching files. None of them is "the current
directory": the session may run in a parent folder holding several repos.

## Names

- `<work-repo>` — the repo the task changes (holds `.git`).
- `<workspace-root>` — holds `work/<task-id>/` and the one glossary,
  `work/domain-glossary.md`: the folder holding the repos in a multi-repo
  workspace, else the repo itself (`ses workspace-root <work-repo>`;
  `$SES_WORKSPACE_ROOT` pins it).
- `<ws>` — `<workspace-root>/work/<task-id>`. A workspace-relative name
  (`evidence/`, `scope-contract.md`) always means `<ws>/…`.
- `<repo-set>` — ANALYSIS scope: every repo under the folder holding the
  repos (`ses list-repos <folder>`).
- `<changed-repos>` — WRITE scope: starts as `[<work-repo>]`, grows only
  through an approved scope-contract change.

## Resolve

1. **A workspace exists** → `ses status show <ws>` gives `work-repo`,
   `workspace-root`, `repos-analyzed`, and per repo `mainline.`, `branch.`,
   `base.`, `worktree.`. Recorded values win; never re-derive them.
2. **No workspace** → `git rev-parse --show-toplevel`. If that fails, look
   at child dirs with `.git`: one → use it and say so; several → ask; none →
   ask for the path.
3. **Repo set** → `ses list-repos <folder>`; show the list and confirm it.
   Excluding a repo is the user's call, recorded as an `excluded` row in the
   contract's Repos table.
4. **Record** → `ses new-task <task-id> auto <pipeline> <work-repo> <repo-set>`
   (`<repo-set>` comma-separated). It prints each repo's mainline from
   origin and the ones it could not tell: confirm them with the user and
   record fixes with `ses status field <ws> mainline.<repo> <branch>`.
   Exit 3 = the id already has a workspace for another repo, pipeline or
   root: show the message and ask (same task → resume; else a new id). A
   workspace's pipeline never changes.

## Analysis reads every repo's mainline

- Search with `ses search --ws <ws> --ref mainline -- <patterns>`: it
  fetches each repo's own mainline, prints counts first, and ends with one
  row per repo (ref@sha, command, result). Keep those rows. A repo with no
  hits is "searched, no references found" — never omitted, because an
  unsearched repo and a repo with no callers look the same. A row is reused
  while its repo's sha is unchanged.
- Read files at the mainline (`git -C <repo> show origin/<mainline>:<path>`),
  never from a checkout: it may sit on another task's branch.
- Cite `<repo>:<path>:<line>`, never bare `file:line`.

## Writing is confined to `<changed-repos>`

- Each changed repo's task branch lives in its own worktree,
  `<ws>/wt/<repo>` (`ses worktree add <ws> <repo> <branch>`, cut from
  `origin/<mainline>`). The repo's own checkout is never switched. Every
  edit, diff, test, verify and commit for that repo runs in the worktree.
- A repo outside `<changed-repos>` gets no code, branch or worktree;
  `ses checkpoint verify` fails on a task commit there. Finding that a
  sibling must change is a finding for the gate, not a licence to edit.
- Multi-repo task: one workspace; each impl-doc step names one repo; the
  impl doc states the deploy order and whether the window between deploys
  is acceptable.
- A change request changes exactly one repo (`ses worktree add` refuses a
  second).

## Repo rules — which standard governs a line

`ses repo-rules <repo> [changed files]` lists a repo's rules: its root
AGENTS.md plus the files it links to, and each nested AGENTS.md above the
changed files (a repo with no root AGENTS.md falls back to conventional
names). Read every file listed; a `missing:` line is an open question.

- **New file** — the rules strictly (nearest nested AGENTS.md first); where
  silent, comparable files' style, then `<root>/standards/`.
- **Change to an existing file** (a new procedure, function or method
  included) — the file's own conventions first, so it stays consistent; the
  rules fill what it doesn't show. Where that continues a rule breach, add
  one PARKED.md line.
- Always: copying a pattern never excuses a bug or a security hole; existing
  identifiers keep their names; untouched lines are never restyled; two
  rules files that contradict each other are an open question. The
  framework never edits a repo's rules files.

## Glossary

`<workspace-root>/work/domain-glossary.md` holds only terms whose meaning
holds in every repo, checked across all of them. A term that means
different things in different repos stays out; the task defines it per repo
in its research notes and designs, and the difference is a finding.
