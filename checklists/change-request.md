# Change request checklist

Judgment the scripts can't check. Run before delivering.

- [ ] Impact analysis found all callers, searching every repo at its mainline, with no-hit repos recorded
- [ ] The escalation rule was applied honestly (objects, external contracts, data migration, more than one repo) and the user decided
- [ ] The mini contract was approved before any code changed; the diff maps one-to-one to it, with nothing opportunistic
- [ ] Regression checks cover the impacted callers, not just the changed object
- [ ] Every PASS has an independent `Expected from`; every A# has its Test cases row and captured data
- [ ] The change follows the repo rules (new file: rules; existing file: its conventions); the Rules check is in the evidence
- [ ] The rollback step is exact; no `open` ASSUMPTIONS.md entry remains
