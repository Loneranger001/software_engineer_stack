# Implementation plan checklist

Judgment the scripts can't check. Run before presenting the impl doc.

- [ ] Every design section of the TDD is covered by a step; no step implements anything outside the contract
- [ ] The system stays consistent between steps; producer before consumer across repos, with the deploy window stated
- [ ] Each step is commit-sized, in one repo, with its own verification and its own rollback
- [ ] The test plan has regression rows for the behaviour in TDD §6; each T# has real test data and a concrete expected value
- [ ] §1 states the shared test data and test order across repos, or that each repo's tests stand alone
- [ ] Deployment is executable by someone else; rollback names previous versions and has its "Rehearsed on dev" line
- [ ] Terse: tables and fragments, no restated design
- [ ] Open ASSUMPTIONS.md entries are presented
