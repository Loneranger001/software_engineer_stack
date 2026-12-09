---
name: grill
description: Adversarial interrogation of the technical design before the implementation document is written - stress-test the TDD with concrete edge-case scenarios, fix the gaps the evidence can answer, and grill the user for the answers it cannot. Runs between /tech-design and /impl-plan; also usable on a change-request analysis for risky CRs.
argument-hint: "[task-id]"
---

# /grill — the design survives the interview, or it changes

> Framework files: `<root>` is what `ses root` prints — run it once. Every
> framework script runs as `ses <command>` (`ses help` lists them). If `ses`
> is not on PATH, use `python3 <skill-dir>/../../bin/ses` in its place —
> `<skill-dir>` is the folder this SKILL.md was loaded from — here and for
> every `ses` below. If neither runs, stop and ask the user (README →
> Install); never guess another path.

The tech-design gates prove the TDD's claims are TRUE (fact-checker) and that
scope is covered (traceability). This stage attacks COMPLETENESS: the cases
nobody wrote down. Its output is a design with fewer surprises, and a log
proving which scenarios were confronted.

## 0. Preamble

1. Load applicable lessons once step 3 has located `<ws>`:
   `ses lessons grill --ws <ws>` — prior corrected assumptions and missed
   edge cases are exactly the scenarios to re-run.
2. Fresh context: the session that wrote the TDD is anchored on its own
   reasoning and grills it least hard. If this conversation authored the
   target document, say so and recommend a fresh session (or `/clear`)
   before Phase 1; if the user declines, note it in the grill log header.
3. Locate the workspace and gate, by pipeline (`ses status get <ws> pipeline`;
   `<ws>` = `<workspace-root>/work/<id>`):
   - **full**: `ses status require <ws> tech-design=approved`, then
     `ses review current <ws> <ws>/tdd.md` — STATUS still reads approved
     during an amendment, and the grill attacks only a TDD whose fact-check
     is done. Grilling an unapproved draft is fine if the user asks — skip
     both and record it in the grill log's header ("grilled an unapproved
     TDD at user request").
   - **change-request** (see "Use on change requests"):
     `ses status require <ws> analyze=done`; the target is `analysis.md`.
4. Read tdd.md (change request: analysis.md — see "Use on change
   requests") and ASSUMPTIONS.md fully — they are what you attack. Read the
   contract and research handoff summaries
   (`ses handoff show <ws>/<doc>`), opening a full section
   when a scenario needs its detail. With an approved functional design
   (`<ws>/fdd.md`; approval in `ses status get <ws> fdd`), read its handoff
   summary too — its business rules (BR#) and exceptions (EX#) are prime
   scenario material. Also read the repo rules research
   recorded (`<work-repo>` from STATUS.md — see
   `<root>/core/repo-resolution.md`), and the affected code.
5. Unknowns follow `<root>/core/decision-protocol.md`. In this
   skill the bias flips: the whole point is to ASK — proceed-and-log is
   reserved for trivia.

## 1. Phase 1 — self-grill (no user interruption yet)

Create `<ws>/grill-log.md` from
`<root>/templates/grill-log.md`.

Instantiate CONCRETE scenarios against the TDD from every category below,
using the task's real objects — "what if BALANCE_SNAPSHOT already has rows
for the rerun date", never "what about idempotency". Minimum one scenario per
category; a category that truly cannot apply is marked `n/a` with a reason.

- **Data**: nulls/empty sets, duplicates, zero-rows-affected, boundary values
  (0, negative, max), unexpected volumes, bad encodings/formats
- **Lifecycle**: rerun with same input (idempotency), restart after mid-run
  failure, concurrent execution, partial success/failure ordering
- **Interface**: callers sending the old format, missing/extra fields,
  consumers NOT in the research call graph (search with broader patterns via
  `ses search`; a research row is reused only for the same pattern, in a
  repo whose sha is unchanged — a broader pattern is a new search),
  contract version skew
- **Temporal**: date boundaries, month/year-end, DST/timezone, late-arriving
  or backdated data
- **Environment**: DB unreachable mid-run, missing config/env var, disk
  full/file undeliverable, credentials expired
- **Security/ops**: injection surfaces, missing grants, log noise vs silence,
  alerting on the new failure modes
- **Deploy/rollback**: deploy while the batch is running, sessions holding
  discarded package state (ORA-04068), dependents left INVALID after a
  recompile, grants/synonyms lost on recreate, multi-repo deploy order and
  the window between, rollback after a backfill or migration already ran

For each scenario, answer FROM the TDD and the code — with a source reference
(TDD §, `<repo>:<path>:<line>`, or evidence). Decision-protocol §1 applies hard: if the
code or dev DB can answer it, check it, don't reason about it — run queries
through `ses capture <ws>/evidence grill-<n> -- …` so the cited evidence can
be re-run. Verdicts:

- `covered` — the design handles it; cite where. A failure that stops
  loudly (an error raised, a non-zero exit) with nothing half-committed,
  and that a rerun recovers from, is covered with no new design — cite the
  code that does it — when it stops only the failing item, or when the
  contract, an approved FDD (BR#, EX#) or a repo rule accepts stopping the
  whole run. When none of them decides between stopping the run and
  skipping the item, that is a choice between behaviours: `ask-user`, with
  "fail loudly" as the proposed default.
- `gap-fixed` — only when ALL hold: exactly one defensible behaviour (a repo
  convention or an outright defect — cite it); the fix traces to an existing
  S#/A#; and it passes decision-protocol §2 (reversible, no data-changing or
  external-contract surface). EDIT the TDD now — design section, plus a §7
  Verification-approach entry `G<n>` (its grill-log row) when testable —
  added to the row whose test proves it ("TS10, G3") or as a new row —
  so /impl-plan plans a test for it — and log the fix. The fix is the
  smallest edit that closes the scenario: nothing the subtraction pass
  below would cut. Any choice between
  behaviours (replace, reject or merge?) is `ask-user`, however obvious.
- `ask-user` — needs domain or business knowledge the repo cannot provide,
  or a design choice the evidence cannot settle.
- `out-of-scope` — a real scenario the scope contract excludes; cite the
  exclusion. No exclusion covers it and the design doesn't handle it →
  `ask-user`, never assumed out.

A scenario that research or tech-design should have caught (a caller
missed, a claim that proves wrong) gets its stage in the log's "Upstream
miss" column — /retro turns those into lessons.

Then the **subtraction pass**, over TDD §4 and §5 after the scenarios
(their `gap-fixed` edits included). List what the design adds: one row per
object it adds or changes (a new table with its columns is one row), and
one per parameter, config entry, abstraction (a package, class or module
for one routine, a wrapper, a generic layer), extension point, or retry or
validation mechanism. Log each in the grill log's Subtraction table,
numbered on from the scenarios, with what needs it — an S#, A#, FR#, TS#
or G#, an approved FDD's BR# or EX#, a repo rule or convention, or a
framework rule (a data change's migration and rollback):

- `keep` — cite what needs it.
- `cut` — nothing needs it, and removing it changes no data and no
  external contract (otherwise `ask-user`). Remove it from the TDD now,
  everywhere the TDD names it, and log the cut; it goes in the change list
  like any other edit (§3 step 3).
- `ask-user` — something might need it, but nothing in the TDD says so (a
  later use, an operational preference). Asked in phase 2 with "cut" as the
  proposed default. The answer makes it `kept` or `cut`; a user who will
  not decide keeps the design as it is (`kept`, their words in the Note).

A §10 alternative that misses nothing the chosen design needs (the set
above and the §9 targets) and does it with less is `ask-user`: the user
chooses between the two designs. If they choose the alternative, stop the
grill: write the Close line as `stopped <date>: user chose §10 <alternative>`
and amend the TDD through /tech-design ("Changes after approval" once it is
approved), the grill's edits so far included in that one approval. Then run
/grill again on the amended TDD with fresh tables: move the stopped run's
under a `## Stopped run <date>` heading at the end of the grill log, where
the evidence they cite stays sealable. Nothing in a stopped run is skipped
or carried over.

Also collect **terminology challenges**: any term the brief/TDD uses that has
two defensible readings ("balance: ledger or available?"). Consult
`<workspace-root>/work/domain-glossary.md` first — a documented, user-confirmed term with one
meaning is not a challenge; a term the brief BENDS away from its entry, or an
entry still `unconfirmed`, IS. An entry marked `from-code` was read from the
code but never confirmed: when this design relies on it, it is a challenge
too — the user's answer makes it `user-confirmed`. Surviving challenges are always
`ask-user` — never resolve terminology by assumption.

## 2. Phase 2 — grill the user

Take the `ask-user` list — scenarios and subtraction rows — and interview
the user until it is EMPTY:

- Ask as concrete scenarios with the real objects and a proposed default
  ("The extract reruns for a date that already has GBP rows — replace them,
  reject the run, or merge? Current design silently replaces (tdd §4.2).").
- Group by theme; one theme at a time, highest blast radius first
  (data-changing and external-contract questions lead, so whatever is left
  when the user tires is cheap) — through the harness's ask-user tool
  where it has one, up to 4 questions per round. Do not dump twenty questions at once,
  and do not stop at one round if answers spawn follow-ups — that's the
  grilling.
- Every answer lands immediately: TDD design section updated, §7 `G<n>` row
  added when testable, terminology recorded in the grill log (and the TDD overview
  if load-bearing). Resolved terms that hold in every repo also update
  `<workspace-root>/work/domain-glossary.md` marked `user-confirmed` — that's how the next task
  skips this question; a repo-specific answer stays in the TDD and grill log. An answer that changes a business rule or exception
  of an approved FDD amends the FDD first; the TDD follows it, never leads.
  The FDD amendment is checked as /func-design "Changes after approval"
  says (scoped fact-check, both lints, handoff check), and it is approved
  together with the TDD edits in §3 step 3 — one change list, one approval —
  unless the user asks to approve the FDD on its own first.
- The user may DEFER a question ("accept the risk", "later CR") — record the
  user's words verbatim in the grill log and as a PARKED.md row, numbered P# (found during
  grill), which is what /deliver's release notes and scope audit read, and
  add a TDD §11 Risks row in plain words per `<root>/standards/writing.md`
  (Mitigation: `Accepted by <who> on <date>: <what they accepted>`) — an
  accepted risk is handed over, not forgotten.
  Deferred is a user decision; unanswered is not a terminal state.

## 3. Close the stage

1. Self-check with `<root>/checklists/grill.md`.
2. Every TDD edit updates the TDD's handoff summary in the same edit — its
   Verification line names every `G#` row, which
   `ses handoff check <ws>/tdd.md` enforces like A#; re-run it before
   closing. Every edit is written to `<root>/standards/writing.md` like the
   rest of the TDD; `ses prose-lint <ws>/tdd.md` must pass — fix it before
   the fact-check, since a rewrite can change a meaning.
3. An approved TDD the grill edited is re-approved, never silently changed —
   whatever the size of the edits. Present ONE change list built from the
   grill log's TDD- and FDD-changing rows, Subtraction cuts included
   (`#n · FDD|TDD § · before → after`,
   one line each, the FDD rows first, since the TDD follows them), and say
   that the edits are fact-checked once the user has decided, in step 4. One
   approval covers both documents. An edit the user rejects is reverted and
   its row goes back to `ask-user` — it is never fact-checked. No TDD
   edits, or an unapproved TDD, needs no re-approval: go to step 4.
4. If the grill edited the TDD (`gap-fixed`, Subtraction cuts, user
   answers), fact-check the
   edits that stand, once, after the user's decisions: run the procedure in
   `<root>/com.github.copilot/agents/doc-fact-checker.agent.md` on tdd.md,
   scoped to the edited sections — delegated per `<root>/core/reviewers.md`
   ("Re-checks": one per gate).
   `ses review changed <ws> <ws>/tdd.md` lists them; when the TDD's only
   fact-check predates 0.18.0, take them from the grill log's TDD-changing
   rows. A fix that adds a claim about existing behaviour is exactly what
   the tech-design fact-check never saw. Keep each report the moment it
   returns
   (`ses review record <ws> doc-fact-checker tdd-grill --mode <mode> --doc <ws>/tdd.md --scope "§…" <report>`),
   resolve all findings — a fix goes back to the user as its own change —
   and re-check what changed until
   `ses review require <ws> doc-fact-checker tdd-grill` passes. Then record
   the re-approval, telling the user how the fact-check ran (name a
   self-pass): a TDD header note (`re-approved after /grill <date>: <n> edits`) and
   `ses status set <ws> tech-design=approved --note "re-approved after grill, <n> edits"`;
   an FDD amended in the same list gets its header note and
   `ses status field <ws> fdd "approved <date> by <who> (amended after grill)"`.
5. Seal the evidence the grill's probes produced — the TDD and grill log
   now cite it: `ses checkpoint seal <ws>`.
6. Record (full pipeline):
   `ses status set <ws> grill=done --next "Run /impl-plan."` — or, when the
   TDD was grilled unapproved, `--next "Get the TDD approved (/tech-design
   §2 steps 5-6), then run /impl-plan."`, since /impl-plan gates on that
   approval. If the user explicitly skipped the grill:
   `grill="waived by <who> <date>: <reason>"`. A change request closes as
   "Use on change requests" says.

## Use on change requests

For a borderline CR (escalation factors near the threshold in
/change-request §1), run this skill against `analysis.md` instead of a TDD.
Run it after the mini scope contract (/change-request §2) is drafted and
before the user approves it, so one approval covers the grill's edits. The
categories, verdicts and both phases are unchanged; these parts differ:

- **Inputs** (§0.4): analysis.md and ASSUMPTIONS.md; there is no contract,
  research or FDD summary to read.
- **Traceability**: the mini contract's **Change** bullets carry no IDs, so
  a `gap-fixed` fix traces to one of them instead of an S#, and is edited
  into analysis.md. A testable fix or answer adds the next acceptance criterion
  A# tagged `(grill #<n>)` instead of a TDD §7 `G<n>` row. An
  `out-of-scope` verdict cites a **Not changing** bullet. The subtraction
  pass runs over the change analysis.md proposes. Each element traces to
  what the request asks (`<ws>/brief.md`), an A# tagged `(grill #<n>)`, or a
  rule — never to a Change bullet, which is the draft being trimmed; a cut
  is edited into analysis.md. An answer that
  pushes the change past the escalation rule stops the grill: tell the user.
- **Deferrals**: the user's words go verbatim into the grill log and
  PARKED.md, plus a line under a **Risks** heading in the mini contract.
- **Closing** (§3): skip the tdd.md steps (handoff check, prose-lint,
  `tech-design` re-approval). If an edit added a claim about existing
  behaviour, fact-check the edited analysis.md sections (doc-fact-checker,
  scoped; record it as target `analysis` with `--doc <ws>/analysis.md`). If `mini-contract` was already approved and the grill changed
  it, present the change list and re-approve once:
  `ses status set <ws> mini-contract=approved --note "re-approved after grill, <n> edits"`.
  A change-request pipeline has no grill stage: write the grill log's Close
  line ("grill done on analysis.md: <n> scenarios, <m> answered by user")
  and continue at /change-request §2 (approval) or §3.

## Fault tolerance

grill-log.md is the resume point: scenarios already verdicted are skipped on
re-run (a stopped run's, under `## Stopped run`, are not); an interrupted phase 2 resumes from the first `ask-user` row without
an answer.
