---
name: change-request
description: Fast path for a small change to an existing interface - impact analysis, mini scope contract, surgical change, verification, delivery. Use for small CRs where the full lifecycle would be overkill; escalates to the full pipeline if impact analysis shows the change is not small.
argument-hint: <change description or CR reference> [task-id]
---

# /change-request — small change, full discipline

> Framework files: `<root>` is what `ses root` prints — run it once. Every
> framework script runs as `ses <command>` (`ses help` lists them). If `ses`
> is not on PATH, use `python3 <skill-dir>/../../bin/ses` in its place —
> `<skill-dir>` is the folder this SKILL.md was loaded from — here and for
> every `ses` below. If neither runs, stop and ask the user (README →
> Install); never guess another path.

The compressed pipeline: `analyze → mini-contract → change → verify → deliver`.
Small change does NOT mean lowered standards — it means fewer documents, same
verification, same scope discipline.

## 0. Preamble

1. Load applicable lessons: `ses lessons change-request` — it prints only
   the matching entries; don't read the lesson files whole. Once the
   workspace exists, re-run it as `ses lessons change-request --ws <ws>`: the
   repos and languages then come from STATUS.md, and lessons tagged for
   another repo drop out.
2. Resolve `<work-repo>`, `<workspace-root>`, and the `<repo-set>` per
   `<root>/core/repo-resolution.md` (cwd is not assumed to be
   the repo; sibling repos are in analysis scope by default), then create the
   workspace:
   `ses new-task <task-id> auto change-request <work-repo> <repo-set>`
   (or resume from an existing workspace, taking all of them from
   `ses status show <ws>`, where `<ws>` =
   `<workspace-root>/work/<id>`).
3. Store the CR text as `<ws>/brief.md`.
4. Unknowns follow `<root>/core/decision-protocol.md`:
   proceed-and-log only for high-confidence, reversible, in-scope calls
   (→ ASSUMPTIONS.md); interface-contract and data questions always ask.

## 1. Impact analysis

Analyse the mainline, never a checkout: a repo's checkout may be on another
task's unmerged branch. Each repo's mainline is `mainline.<repo>` in STATUS.md
(`ses new-task` records the ones origin names; confirm them with the user
and record the rest with `ses status field <ws> mainline.<repo> <branch>`).
`ses search --ws <ws> --ref mainline` fetches and searches each one; a failed
fetch is labelled "possibly stale", never skipped silently.

1. Read the target interface fully at `origin/<mainline>` (spec and body /
   whole script, not just the lines to change —
   `git -C <repo> show origin/<mainline>:<path>`). If /understand left an interface map that names it
   (`<workspace-root>/work/*/interface-map.md`), start from it — check its
   recorded commit for staleness, then deepen rather than re-derive.
2. Find ALL callers and dependents **in every repo of `<repo-set>`** (from
   STATUS.md, else enumerate with
   `ses list-repos <repos-folder>` and record the
   list): search object/proc/script names, imports, scheduler references,
   config and deployment manifests with
   `ses search --ws <ws> --ref mainline -- <patterns>` — counts
   first in every repo, then open only the hits that matter. Paste its per-repo rows
   (command, sha, result) into analysis.md, including repos that returned
   nothing — "no other repo uses this" is
   a claim, and on the fast path it is the claim most likely to be wrong,
   because the change looks small precisely when nobody has looked outside the
   obvious repo. Cite findings as `<repo>:<path>:<line>`.
3. Read the rules files `ses repo-rules <work-repo> <files>`
   lists, and follow them; none listed → framework `standards/` plus the
   surrounding code's style.
4. Write `<ws>/analysis.md`: current behaviour (source-referenced),
   callers found, blast radius, and the proposed change sketch. Then
   `ses status set <ws> analyze=done`.

**Escalation rule**: if the analysis shows >3 objects changing, an interface
contract change affecting external callers, data migration, or **changes
landing in more than one repo** (coordinated branches and a deploy order are
not a fast-path change) — tell the user this is not a small change and
recommend the full pipeline (/intake). Let them
decide; record the decision and its reason at the top of `analysis.md`.
- **Escalated**: the full pipeline is a new task — a workspace's pipeline
  never changes, so `/intake` runs under a NEW task id. Copy `brief.md` to
  it, and give /research this workspace's `analysis.md` as prior analysis
  (its search rows stay reusable while the repo shas are unchanged). Then
  close this workspace:
  `ses status set <ws> mini-contract="waived by <who> <date>: escalated to <new-id>"`
  and `ses status next <ws> "Escalated to <new-id> — nothing further here."`
- **Kept on the fast path** but borderline: recommend /grill against
  analysis.md after drafting the mini contract (§2) and before its approval,
  so one approval covers the grill's edits.

## 2. Mini scope contract (approval gate)

Append to `analysis.md` and get explicit user approval before touching code
(present any open ASSUMPTIONS.md entries alongside, decision-protocol §4):

- **Change**: exactly what will change (objects, behaviour before → after)
- **Not changing**: adjacent things deliberately left alone
- **Acceptance criteria** A1…An: how each is verified (≥1 per change, plus
  a regression check per impacted caller) — the IDs the evidence, release
  note and scope audit key on
- **Rollback**: the exact revert/redeploy step

On approval: `ses status set <ws> mini-contract=approved --note "by <who>"`.

## 3. Change

0. Gate: `ses status require <ws> mini-contract=approved` — non-zero exit = stop.
1. Check the branch out in its own worktree:
   `ses worktree add <ws> <repo-name> <branch>` (base: `mainline.<repo>`), the branch
   named per the repo rules (else the repo's existing branch naming). It is
   cut from `origin/<mainline>`, the repo's own checkout is left as it is,
   and it records `branch.<repo>`, `base.<repo>` and `worktree.<repo>`. From
   here `<wt>` is `ses status get <ws> worktree.<repo-name>`: every edit,
   diff, test and commit happens there. Only the repo the mini contract
   names is touched — a caller found in another repo is reported, not
   quietly fixed. A second repo exits 3: that is the escalation rule (§1).
2. Surgical diff only. Anything else you itch to fix → PARKED.md. Write
   the least code the Change bullets need: call what the repo already has
   before writing anything new.
3. Follow the rules of the repo the file lives in (`ses repo-rules <repo>
   <file>` — not necessarily `<work-repo>`'s), split as
   `<root>/core/repo-resolution.md` sets out: a new file follows the rules
   strictly; any change to an existing file — a new procedure or function
   included — follows that file's own conventions, the rules filling what
   it doesn't show, then the standards defaults.
4. **Trim and rules check**: read the diff (`git -C <wt> diff HEAD --
   <files>`; a new file whole). Trim first: each function, parameter,
   branch, exception handler and log line the diff adds names the Change
   bullet or A# that needs it, or the standard that requires it (the
   Economy list in
   `<root>/com.github.copilot/agents/code-reviewer.agent.md` is the
   worksheet); delete what has none. Then check every new or renamed
   identifier and every added or changed line against the standard that
   governs it — the rules files for a new file, the file's own conventions
   for an existing one. Fix each violation before §4. A rule breach the file's convention
   carries into the change, or an existing name that breaks a rule, stays
   as it is: one PARKED.md line.
   The result goes into the evidence's Rules check section (§4).
5. `ses status set <ws> change=done` (`ses worktree add` already recorded
   the branch and its base). Nothing is committed yet — commits
   follow verification (§4), so each carries the hashes of the evidence that
   proves it.

## 4. Verify

1. Run /verify-code recipes on every changed file, in `<wt>` (live via `$SES_DB_CONN`/
   `$SES_KSH_HOST`/`$SES_PY` where reachable; static fallback recorded).
2. Run the regression checks for the impacted callers from §1 — the change
   isn't verified until its callers still work.
3. Capture everything to `evidence/` with
   `<root>/templates/test-evidence.md`, running each command
   through `ses capture` with log names starting `cr-` (raw logs land in
   `evidence/raw/`; only its summary goes into the evidence file; a rerun
   after a commit gets a new name). The evidence's Result table has one row
   per acceptance criterion it proves (A1…An): PASS, FAIL, PARTIAL or
   NOT-RUN, the mode it ran in, and `Expected from` — where the expected
   value came from (hand-derived, spec, fixture; never the code under test).
   Each A# also gets its Test cases row and its captured data
   (`cr-A<n>-<what>`, `--ext csv` for rows) for the unit-test workbook
   (`<root>/skills/unit-test-results/SKILL.md` §1); `ses ut-workbook <ws>
   --check` must exit 0 before the commits below hash the evidence.
4. All PASS → commit, one commit per logical unit referencing the task id:
   - take each subject from `ses checkpoint subject <ws> <repo-name> <N> "<desc>"`
     (as /implement §1 step 4: the repo's own `commit-msg` hook decides; exit 3 =
     it rejects every form — ask the user);
   - stage the changed files by name (`git -C <wt> add <files>`, never
     `git add -A` / `git add .` — `work/` may sit inside the repo);
   - end each message with its evidence hash lines from
     `ses checkpoint trailer <ws> <evidence files>` (it refuses while any
     workspace file is staged) (`git commit -m "<subject>" -m "<trailer lines>"`).
   Then `ses coverage <ws>`: every A# needs a recorded PASS. Exit 3 → run
   what it lists, or the user waives a criterion they accept unverified
   (`ses status field <ws> waiver.<A#> "by <who> <date>: <reason>"`; the
   release note names it). Then `ses status set <ws> verify=done`.

## 5. Deliver

A change request delivers itself — /deliver is the full pipeline's stage.

1. Self-check `<root>/checklists/change-request.md`. For
   multi-file changes, also run the audit procedure in
   `<root>/com.github.copilot/agents/scope-auditor.agent.md` against the mini contract —
   delegated per `<root>/core/reviewers.md` — passing `analysis.md` as the contract.
   Keep the report (`ses review record <ws> scope-auditor cr --mode <mode> <report>`);
   `ses review require <ws> scope-auditor cr` must pass before the push.
2. Always, the audit or not: `ses checkpoint verify <ws> --delivery` —
   non-zero exit = stop. It proves the committed evidence hashes still
   match, that the branch holds this task's commits and each carries its
   evidence lines, that no other repo holds a commit of this task, and that
   no workspace file is on the branch about to be pushed.
3. Short release note `<ws>/release-notes.md` (template: release-notes.md,
   trimmed): change, deploy step, rollback step, evidence table — written
   to `<root>/standards/writing.md`; `ses prose-lint <ws>/release-notes.md`
   must pass.
4. Build the unit-test workbook: `ses ut-workbook <ws>` (`--ods` when the
   user wants ODS) → `deliverables/<task-id>-unit-test-results.xlsx`;
   exit 3 is handled as `<root>/skills/unit-test-results/SKILL.md` §2 says.
5. Push the branch (`git -C <wt> push -u origin <branch>`); then
   `ses worktree remove <ws> <repo-name>` (the branch stays; a review fix
   later re-adds the worktree). Report to the user;
   `ses status set <ws> deliver=done`; offer /retro (a one-lesson retro is
   fine for CRs).

## Fault tolerance

Same recovery model as /implement: STATUS.md + branch commits + evidence/ let
any session resume mid-CR without redoing the analysis; a missing worktree is
recreated from its branch (`ses worktree add <ws> <repo-name> <branch>`). On resume run
`ses checkpoint resume <ws>`; exit 3
means uncommitted work — show it and ask keep-or-discard, never fold it in
silently. Each commit ends with the evidence hash lines from
`ses checkpoint trailer <ws> <evidence files>`; §5 step 2 verifies them before the push.
