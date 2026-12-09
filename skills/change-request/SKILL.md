---
name: change-request
description: Fast path for a small change to an existing interface in one repo - impact analysis, mini scope contract, change, verify, deliver. Escalates to /intake when the change is not small.
argument-hint: <change description or CR reference> [task-id]
---

# /change-request — small change, full discipline

> `<root>` is what `ses root` prints. Run framework scripts as `ses <command>`;
> without `ses` on PATH, resolve `python3 <skill-dir>/../../bin/ses`
> (`<skill-dir>` = this file's folder) to one absolute command and reuse it;
> `ses-capture` sits beside `ses` and resolves the same way.
> If neither runs, stop and ask — never guess a path. Read each
> `<root>/core/…` file this skill cites before acting on it, and re-read this
> file after a context compaction or in a new session. The workspace and git
> are the record, not the conversation: check them before redoing a step.

`analyze → mini-contract → change → verify → deliver`. Fewer documents; the
same verification and scope discipline.

## 0. Start

1. Paths and repos per `<root>/core/repo-resolution.md`; create or resume
   the workspace: `ses new-task <task-id> auto change-request <work-repo> <repo-set>`.
   Confirm the repo set and mainlines with the user.
2. `ses lessons change-request --ws <ws>`. Unknowns per
   `<root>/core/decision-protocol.md` — interface-contract and data
   questions are always asked.
3. Store the CR text as `<ws>/brief.md`.

## 1. Impact analysis

1. Read the target in full at the mainline
   (`git -C <repo> show origin/<mainline>:<path>`). Start from an
   /understand interface map if one names it
   (`<workspace-root>/work/*/interface-map.md`; check its commit).
2. Find ALL callers and dependents in every repo:
   `ses search --ws <ws> --ref mainline -- <patterns>` (object names,
   imports, scheduler entries, config, deploy manifests). Paste its per-repo
   rows, including repos with no hits — on the fast path "nobody else uses
   this" is the claim most likely to be wrong.
3. Read the rules `ses repo-rules <work-repo> <files>` lists.
4. Write `<ws>/analysis.md`: current behaviour with sources, callers, blast
   radius, change sketch. `ses status set <ws> analyze=done`.

**Escalate** when the change touches more than 3 objects, changes an
interface external callers depend on, migrates data, or lands in more than
one repo. Tell the user and let them decide; record it at the top of
analysis.md. Escalated → `/intake` under a NEW task id (copy brief.md; hand
analysis.md to /research as prior analysis), then close this one:
`ses status set <ws> mini-contract="waived by <who> <date>: escalated to <new-id>"`.

## 2. Mini contract (approval gate)

Append to analysis.md, and present with the open ASSUMPTIONS.md entries:

- **Change** — exactly what changes, before → after
- **Not changing** — adjacent things deliberately left alone
- **Acceptance criteria** A1…An — how each is verified; at least one per
  change plus a regression check per impacted caller
- **Rollback** — the exact revert or redeploy step

On approval: `ses status set <ws> mini-contract=approved --note "by <who>"`.

## 3. Change

1. Gate: `ses status require <ws> mini-contract=approved`.
2. `ses worktree add <ws> <repo-name> <branch>` (branch named per the repo
   rules). From here `<wt>` = `ses status get <ws> worktree.<repo-name>`. A
   second repo exits 3 — that is the escalation rule.
3. Surgical diff only, to the repo's rules (`<root>/core/repo-resolution.md`
   "Repo rules"). Anything else → PARKED.md.
4. Rules-check the diff (`git -C <wt> diff HEAD -- <files>`) and fix
   violations; carried-over breaches get a PARKED.md line.
5. `ses status set <ws> change=done`. Nothing is committed yet: commits
   carry the evidence hashes, so they follow verification.

## 4. Verify

1. /verify-code recipes on every changed file, in `<wt>`, plus the
   regression checks for each impacted caller.
2. Every command through `ses-capture` with log names `cr-…`; evidence per
   `<root>/templates/test-evidence.md`, one Result row per A# with outcome,
   mode and `Expected from`. Capture each A#'s data and Test cases row per
   `<root>/skills/unit-test-results/SKILL.md` §1, then
   `ses ut-workbook <ws> --check` must exit 0.
3. All PASS → commit per logical unit: subject from
   `ses checkpoint subject <ws> <repo-name> <N> "<desc>"`, files staged by
   name, trailer from `ses checkpoint trailer <ws> <evidence files>`.
4. `ses coverage <ws>` — every A# needs a recorded PASS, or a user waiver
   (`ses status field <ws> waiver.<A#> "by <who> <date>: <reason>"`). Then
   `ses status set <ws> verify=done`.

## 5. Deliver

1. Self-check against `<root>/checklists/change-request.md`. A change of
   more than one file also gets the scope audit per
   `<root>/core/reviewers.md` (scope-auditor, target `cr`, analysis.md as
   the contract); `ses review require <ws> scope-auditor cr` must pass.
2. `ses checkpoint verify <ws> --delivery` must pass.
3. `<ws>/release-notes.md` from the release-notes template, trimmed to
   change, deploy, rollback and evidence; `ses prose-lint <ws>/release-notes.md`
   passes.
4. `ses ut-workbook <ws>` (`--ods` if asked).
5. `git -C <wt> push -u origin <branch>`, then
   `ses worktree remove <ws> <repo-name>`. Report;
   `ses status set <ws> deliver=done`; offer /retro.

Resume like /implement: `ses checkpoint resume <ws>`; exit 3 means
uncommitted work — show it and ask keep or discard.
