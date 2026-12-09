---
name: func-design
description: Produce a functional design document (FDD) - what the system does, when, and under which business rules, with each component's logic as numbered plain-language steps and data named at table/column level, but no code, SQL, pseudocode, or DDL. Works forward (a proposed change, from an approved scope contract or a brief), as-built (existing functionality), or for a change already implemented (before vs after, from the delivered diff); fact-checked against the code, linted, user-approved, and converted as written. Use when a functional design, functional specification, FDD, or business-readable description of a package, job, interface, or change is needed - including after the change was built - to discuss with non-technical stakeholders.
argument-hint: "<task-id> | brief <path> | as-built <component> | change <repo> <base>..<head>"
---

# /func-design — functional design document

> `<root>` is what `ses root` prints. Run framework scripts as `ses <command>`;
> without `ses` on PATH use `python3 <skill-dir>/../../bin/ses` (`<skill-dir>`
> = this file's folder). If neither runs, stop and ask — never guess a path.

Produce `<ws>/fdd.md` and get it approved. The FDD says WHAT the solution
does, in the stakeholders' language; the TDD says HOW. It is optional in
every pipeline — nothing gates on it.

| You type | Mode | Runs |
|---|---|---|
| `/func-design PROJ-123` | forward, or change once implemented | attached to that task |
| `/func-design brief docs/brief.md` | forward | standalone |
| `/func-design as-built ORDER_EDI_SQL` | as-built | standalone |
| `/func-design change repo-a main..feature/PROJ-123` | change | standalone |

- **forward** — requirements from the contract or a brief; existing
  behaviour it relies on is still read from the code.
- **as-built** — a component as it stands, verified against the code.
- **change** — a built change, before vs after. The code is the truth; where
  it departs from the contract or TDD, raise a Q# — never smooth it over.

## 0. Start

1. Paths and repos per `<root>/core/repo-resolution.md`; unknowns per
   `<root>/core/decision-protocol.md` (a business rule the inputs don't
   settle is a Q#, never invented).
2. **Attached** (a task id) — mode from `ses status get <ws> pipeline` and
   progress:
   - `full`, not implemented → forward. Gate: `ses status require <ws> research=done`.
     Read the contract in full (every S# → at least one FR#, every A# → a
     scenario) and the research summary. If the TDD is approved, the FDD
     must agree with it; a disagreement goes to the user.
   - `full`, implemented → change. Gate: `ses status require <ws> implement=done`.
     The change is each `branch.<repo>` against its mainline.
   - `change-request` → change. Gate: `ses status require <ws> verify=done`.
   Progress is recorded in the `fdd` field, not as a stage.
3. **Standalone** — `ses new-task <task-id> auto func-design <work-repo> <repo-set>`,
   then `ses status field <ws> fdd-mode <mode>` and
   `ses status field <ws> source "<brief | component | repo base..head>"`.
   Agree the scope in two sentences and record it
   (`ses status field <ws> doc-scope "..."`).
4. **Change mode**: pin the refs —
   `ses status field <ws> change-base <sha>` and `change-head <sha>`
   (`change-base.<repo>`/`change-head.<repo>` per repo when several).
5. `ses lessons func-design --ws <ws>`. Read the glossary and the rules
   `ses repo-rules <work-repo>` lists. If they or the user prescribe an FDD
   format, map onto it (`ses status field <ws> doc-format "..."`); if that
   format needs content the lint flags, record the kinds in `fdd-lint-allow`
   and pass them as `--allow` — never otherwise.

## Abstraction rules

| Belongs in the FDD | Belongs in the TDD (or nowhere) |
|---|---|
| Component names as identifiers | Code, SQL, PL/SQL, shell or Python |
| Logic as numbered plain-language steps; decision tables | Pseudocode: loops, cursors, bulk binds, variables |
| `table.column` where it carries meaning, with code values | DDL, data types, indexes, hints, sequences |
| Business limits in words ("up to 30 characters") | `VARCHAR2(30)`, `NUMBER(12,2)` |
| What a failure means, who is told, how it is recovered | Exception mechanics, `ORA-` codes, log tables |
| Rerun behaviour as a business effect | Commit points, restart mechanics |

Litmus test: a business analyst can follow the sentence, and two developers
could implement it differently and both satisfy it. A 400-line procedure is
5–10 steps.

- ✗ "Open cursor c_po on ORDHEAD, bulk-collect, loop" — code in prose.
- ✓ "Select every approved purchase order (`ORDHEAD.STATUS` = 'A') not yet
  sent (`ORDHEAD.EDI_SENT_IND` = 'N')."

`ses fdd-lint <ws>/fdd.md` is the mechanical floor. Fix a finding by lifting
the content to the functional level, never by rewording around the pattern.

**Writing** — `<root>/standards/writing.md`: about the system, never how the
document was made; §1 alone tells the reader what changes and what to
decide. The handoff summary and Appendix A are exempt.

## 1. Analyze

1. Requirements:
   - forward, attached — every in-scope S# → FR#s citing it. An FR# with no
     S# is out of scope.
   - forward, standalone — FR#s from the brief, each citing its section.
   - as-built — read the target completely and trace one real flow, error
     paths included. Start from an /understand interface map if one exists
     (`<workspace-root>/work/*/interface-map.md`; check its commit).
   - change — `ses review-diff <repo> <change-base> <change-head>`, then
     `--file` per file; read each changed component at both ends. FR#s cite
     the head commit (attached: also the S#, or the CR's A#). A change with
     no S#, or an S# with no change, is a Q#.
2. Existing behaviour always comes from the code: entry points, callers and
   schedules, data, outputs and consumers, error paths — searched across
   every repo with `ses search --ws <ws> --ref mainline`.
3. Confirm every table, column and code value against the schema (DDL in
   the repo, or the live dictionary through `ses capture`). New ones are
   marked `new` and must not collide.
4. Build Appendix A (claim → source) as you go. Change mode cites the head
   commit for "after", the base commit for "before".
5. Standalone: `ses status set <ws> analyze=done`.

## 2. Draft

1. Copy `<root>/templates/fdd.md` → `<ws>/fdd.md`. Fill §2.1 first; every
   FR# lands in a §5 step and a §14 scenario (attached forward: every A# in
   §14 too).
2. §4 flow from the traced flow or research call graph. Forward and change
   modes fill "Before and after" with concrete rows.
3. §5: one subsection per component; steps cite BR#, EX# and `table.column`;
   each rule stated once in §6, each failure once in §9. Change mode marks
   steps `(new)` or `(changed)`. No section dropped — "None" is stated.
4. `ses fdd-lint [--allow <kinds>] <ws>/fdd.md` and `ses prose-lint <ws>/fdd.md`;
   fix every finding.
5. Standalone: `ses status set <ws> draft=done`.

## 3. Gates

1. Self-check against `<root>/checklists/func-design.md`.
2. Fact-check per `<root>/core/reviewers.md` (doc-fact-checker, target
   `fdd`, `--doc <ws>/fdd.md`; pass the mode, and in change mode the refs).
   Fixes stay functional. Re-lint after fixes; re-check until a report
   passes. Standalone: `ses status set <ws> fact-check=done`.
3. Write the handoff summary; `ses handoff check <ws>/fdd.md` and both lints
   pass.
4. Present fdd.md, its summary, open Q#s, how the fact-check ran, and the
   open ASSUMPTIONS.md entries. An open Q# needs the user's explicit
   deferral, recorded in §13. Revisions are re-checked once, after approval;
   then `ses review require <ws> doc-fact-checker fdd` must pass. Record
   the approval in the header and:
   - Attached: `ses status field <ws> fdd "approved <date> by <who>"`. If
     the TDD is already approved, it must take the FDD in before /impl-plan:
     `ses status next <ws> "Amend the TDD for the approved FDD, re-check and re-approve it."`
   - Standalone: `ses status require <ws> fact-check=done`, then
     `ses status set <ws> approval=approved --next "Deliver the FDD."`

## 4. Deliver

fdd.md is the deliverable, converted as written. Ask for formats unless
`ses status get <ws> formats` answers it, record them, and convert with
`ses md2docx | ses md2pdf | ses md2confluence` into `<ws>/deliverables/`
(attached forward mode can leave this to /deliver). List deferred Q#s.
Standalone: `ses status set <ws> deliver=done`.

## Changes after approval

Never edit an approved FDD silently. An amendment re-runs both lints and
the handoff check on each edit, gets one scoped re-check after its last
edit, passes `ses review require <ws> doc-fact-checker fdd`, and is
re-approved (`fdd "approved <date> by <who> (amended)"` attached,
`ses status set <ws> approval=approved --note "amended"` standalone). When a
later stage finds the FDD wrong, the FDD is amended first; the TDD never
quietly departs from it. Change mode: if the code moves, re-pin
`change-head` and re-run from §1.
