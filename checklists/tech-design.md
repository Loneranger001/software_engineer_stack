# Tech design checklist

Judgment the scripts can't check. Run before presenting the TDD.

- [ ] §2 maps every in-scope item (and every FR# of an approved FDD) to a design section; nothing is designed for an exclusion or for no item
- [ ] No section contradicts an approved FDD's business rules or exceptions; a needed departure went back as an FDD amendment
- [ ] Every claim about existing behaviour cites `<repo>:<path>:<line>` or a decision — never a workspace file
- [ ] §6 names the repo of every affected caller; "no callers affected" rests on the search across every repo
- [ ] Data changes carry migration, backfill and rollback per object
- [ ] As-is and to-be flows agree with the research call graph
- [ ] §7 has a viable test for every criterion; §8 states each operational line, "none" explicitly; §9 covers performance, security and operability
- [ ] At least one alternative was considered and its rejection justified
- [ ] §1 alone gives the approach, the main risk and what to decide; business terms are listed (global ones verbatim from the glossary)
- [ ] Research questions are resolved or carried as §11 risks; open ASSUMPTIONS.md entries are presented, design-shaping ones promoted
