# Tech design checklist

Run before presenting the TDD for approval.

- [ ] Traceability table maps EVERY in-scope item to a design section (no orphans either way)
- [ ] Nothing in the design implements an out-of-scope/non-goal item
- [ ] An approved FDD passed `ses review current <ws> <ws>/fdd.md` before the TDD built on it
- [ ] If an approved FDD exists: every FR# is traced in §2 and every TS# and contract A# is named in a §7 row (`ses handoff check` enforces it), and no section contradicts its business rules (BR#) or exceptions (EX#) — a needed departure was re-approved as an FDD amendment
- [ ] Every claim about existing behaviour carries a source reference (`<repo>:<path>:<line>`, query, doc) — never research-notes.md or another workspace file
- [ ] §1 Overview lists every business term relied on: global ones with their `Meaning` line copied verbatim from `<workspace-root>/work/domain-glossary.md` (none re-defined), repo-specific ones defined for their repo
- [ ] Interface impact analysis is backed by the research call graph — "no callers affected" is proven, not assumed
- [ ] Data model changes include migration/backfill AND rollback for each object
- [ ] Design follows the conventions of the repo each component lands in (or standards/ defaults where that repo is silent)
- [ ] Interface impact names the repo of every affected caller; "no callers affected" cites the search across every analyzed repo
- [ ] As-is and to-be flow diagrams present and consistent with the research call graph
- [ ] Verification-approach table covers every acceptance criterion (an untestable criterion blocks approval); operational impact stated line by line, "none" explicit
- [ ] Non-functional section addresses performance, security, operability — or states why not applicable
- [ ] At least one alternative was considered and its rejection justified; §10 weighs the simplest option that meets the scope and names what it misses (an A#, FR#, TS#, BR#, EX#, §9 target, repo rule or convention, or framework rule) — or says it is the chosen design
- [ ] Everything in §4–§5 is needed by an S#, A#, FR#, TS#, an approved FDD's BR# or EX#, a repo rule or convention, or a framework rule: no parameter or config entry for a value that never varies, no abstraction with one user, no extension point for a later task
- [ ] doc-fact-checker ran on the whole TDD once, each report is kept the moment it returned (`ses review record --doc`), every later check re-checked only what `ses review changed` listed — once per gate, with revisions batched into one re-check before approval was recorded — its findings were resolved, and `ses review require <ws> doc-fact-checker tdd` passes after the last revision; a self-pass is named to the user
- [ ] Open questions from research are resolved or explicitly carried as risks
- [ ] ASSUMPTIONS.md reviewed — open entries presented for ratification; design-shaping ones promoted into the TDD (decision-protocol §4)
- [ ] `tech-design=approved` is set (`ses status`) only after the user's explicit approval
- [ ] Handoff summary written last and `ses handoff check` passes (every ID in the body is in the summary; contract version current)
- [ ] Written to `<root>/standards/writing.md` throughout: §1 says the approach, the main risk, and what to decide; plain words and short sentences; about the system, never about how the design was made; no coined noun stacks or slashes; IDs in brackets or columns, never in place of the words
- [ ] `ses prose-lint` passes on tdd.md — each finding fixed by rewriting the sentence, not by dodging the pattern
