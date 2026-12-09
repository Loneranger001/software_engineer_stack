# Functional design checklist

Judgment the scripts can't check. Run before presenting the FDD.

- [ ] Every step passes the litmus test: a business reader follows it, and two implementations could both satisfy it — no code in prose
- [ ] Every FR# lands in a §5 step and a §14 scenario; attached forward mode: every S# sources an FR#, every A# is in §14, no FR# lacks an S#
- [ ] Change mode: every file in the review-diff plan is reflected; new and changed steps are marked; departures from the contract or TDD are Q#s
- [ ] "Before and after" (forward and change modes) has concrete rows a stakeholder can picture
- [ ] Each business rule is stated once in §6; multi-condition rules have a decision table; every failure path has an EX# with who is told and the recovery
- [ ] Every existing table, column and code value was confirmed against the schema; new ones are marked `new` and collide with nothing
- [ ] Actors, triggers and consumers come from the code and the cross-repo search; every statement about existing behaviour has an Appendix A row
- [ ] §1 lists the business terms (global ones verbatim from the glossary); no section dropped — "None" stated
- [ ] Open Q#s are answered, or deferred by the user and recorded in §13; open ASSUMPTIONS.md entries are presented
