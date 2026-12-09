---
name: implement
description: Execute the approved impl doc step by step in a task worktree - code, verify against dev, capture evidence, checkpoint-commit, code review. Use after /impl-plan.
argument-hint: "[task-id]"
---

# /implement — execute the impl doc, verifiably

> `<root>` is what `ses root` prints. Run framework scripts as `ses <command>`;
> without `ses` on PATH, resolve `python3 <skill-dir>/../../bin/ses`
> (`<skill-dir>` = this file's folder) to one absolute command and reuse it;
> `ses-capture` sits beside `ses` and resolves the same way.
> If neither runs, stop and ask — never guess a path. Read each
> `<root>/core/…` file this skill cites before acting on it, and re-read this
> file after a context compaction or in a new session. The workspace and git
> are the record, not the conversation: check them before redoing a step.

Execute `<ws>/impl-doc.md` exactly: one step at a time, verified and
committed before the next.

## 0. Start

1. Gate: `ses status require <ws> impl-plan=approved`, then
   `ses impl-check <ws>` — a problem it reports is an impl-doc amendment
   before any code.
2. `ses lessons implement --ws <ws>`. Paths per
   `<root>/core/repo-resolution.md`. Unknowns per
   `<root>/core/decision-protocol.md`: any doubt about a data-changing
   statement, an external contract or the approved design stops and asks.
3. Read the contract summary, impl-doc.md whole, the TDD sections each step
   cites, ASSUMPTIONS.md, and the rules of every repo the impl doc changes
   (`ses repo-rules <repo> <files>`).
4. Write `<ws>/rules-checklist.md` from those rules, rebuilt every session:
   one line per checkable rule for the languages and objects touched —
   `R<n> | <repo> | <rule, in its own words> | <file>:<line>`. It is a
   worksheet; the rules files stay the authority.
5. **Resume**: a recorded `branch.<repo>` → `ses checkpoint resume <ws>`.
   Exit 0 → `ses checkpoint verify <ws>` and continue at step N+1. Exit 3 →
   show the user the report and the uncommitted changes and ask: keep and
   finish, or discard and redo. Never fold, stash or discard work without
   that answer. A lost worktree is recreated with `ses worktree add`.

## 1. Setup (first run)

1. Check each impl-doc §1 precondition. Probe `$SES_DB_CONN`,
   `$SES_KSH_HOST`, `$SES_PY` and tell the user up front which steps will run
   in static fallback.
2. Per changed repo: `ses worktree add <ws> <repo-name> <branch>` (base =
   `mainline.<repo>`; none recorded → ask and record it). Exit 3 = the branch
   is checked out elsewhere; let the user free it.
3. `ses status set <ws> implement=in-progress`. From here `<wt>` =
   `ses status get <ws> worktree.<repo-name>` and `<mainline>` =
   `ses status get <ws> base.<repo-name>`.
4. Every commit subject comes from
   `ses checkpoint subject <ws> <repo-name> <N|tests> "<desc>"`, which picks
   the form the repo's commit-msg hook accepts. Exit 3 = the hook rejects
   every form: ask the user.

## 2. Step loop

For each step N, in order, in the worktree of the repo it names:

1. **Code** to the repo's rules as `<root>/core/repo-resolution.md` "Repo
   rules" splits them (new file → rules; existing file → its conventions).
   Touch only the files the step names; if it needs another, append a note
   to the impl-doc row first.
2. **Rules check** the diff (`git -C <wt> diff HEAD -- <files>`; new files
   whole): every new or renamed identifier and every changed line against
   the standard that governs it. Fix violations now; a breach the file's
   convention carries stays, with a PARKED.md line.
3. **Verify** with the step's Verify column and the /verify-code recipes,
   every command through `ses-capture` with log names `step<N>-…`. Write
   `evidence/step<N>-<desc>.txt` from `<root>/templates/test-evidence.md`,
   including the Rules check.
4. **On failure** fix, rules-check the fix, re-verify. If the fix breaks the
   design, STOP and propose a TDD or impl-doc amendment.
5. **Scope guard**: stage the step's files by name (never `git add -A` or
   `.`). Every staged file (`git -C <wt> diff --cached --name-only`) and the
   branch so far (`ses review-diff <wt> <mainline> HEAD`) must map to an
   in-scope item in a repo the contract lets change. A change needed in
   another repo stops the loop and goes to the user. Anything else you
   notice → PARKED.md.
6. **Commit** in the worktree: `git commit -m "<subject>" -m "<trailer>"`,
   the trailer being what `ses checkpoint trailer <ws> --prefix step<N>-`
   prints (it refuses while a workspace file is staged). The task's first
   commit also names `evidence/SEALED.sha256`. One step, one repo, one
   commit. The commit is the resume point; track the loop in the harness's
   todo tool if it has one, but a new session resumes from the commits.

**Rollback rehearsal** (steps with DDL or a data migration): once the step
verifies, run its rollback on dev, check the old state is back, re-apply and
re-verify. Capture it as `step<N>-rollback-…`, write
`evidence/step<N>-rollback.txt`, and name it on impl-doc §5 "Rehearsed on
dev". A rollback that cannot be made to work goes to the user as a risk.

## 3. Test plan

Run the full impl-doc test plan through `ses-capture` with log names
`tests-<date>-…`; write `evidence/tests-<date>.txt` with one Result row per
T#: outcome (PASS, FAIL, PARTIAL, NOT-RUN), mode, and `Expected from` — the
scenario, spec or a fixture, never the code under test. Capture each T#'s
data and write its Test cases row per
`<root>/skills/unit-test-results/SKILL.md` §1, then
`ses ut-workbook <ws> --check` must exit 0.

- A failure: fix it in the step whose files it touches, re-verify under
  `step<N>-fix-…`, commit as `step <N>: fix <what>`, then re-run the
  affected T#s under a new `tests-<date>-` name.
- All pass: record the evidence in an empty commit on `<work-repo>`'s
  branch, subject `ses checkpoint subject <ws> <repo-name> tests "test plan <date>"`,
  trailer `ses checkpoint trailer <ws> evidence/tests-<date>.txt <its raw logs>`.
  Then `ses coverage <ws>`.

## 4. Review gate

1. Code review per `<root>/core/reviewers.md`, one pass per changed repo
   (code-reviewer, target `<repo-name>`). Fix findings as `step <N>: fix`
   commits with their own evidence, or record a waiver — a standards finding
   only by the user. The reviewer's PRE-EXISTING list goes to PARKED.md.
   `ses review require <ws> code-reviewer <repo-name>` must pass per repo.
2. Self-check against `<root>/checklists/implement.md`.
3. `ses status set <ws> implement=done --next "Run /deliver."` If
   `ses coverage <ws>` exits 3, tell the user each row and append them:
   `--next "Run /deliver. Not verified yet: <IDs>"`.

If the environment drops mid-task, continue in static fallback, mark the
evidence `mode: static-fallback`, and list the pending live checks with
`ses status next <ws> "..."`.
