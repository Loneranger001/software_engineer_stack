# Implement checklist

Judgment the scripts can't check. Run before marking implement done.

- [ ] Every step ran in order, in its own worktree, with its evidence and one checkpoint commit — never batched, never spanning repos
- [ ] Every step with DDL or a data migration had its rollback rehearsed on dev
- [ ] Live verification ran wherever the environment was reachable; static fallback is recorded where not
- [ ] Every PASS has an independent `Expected from`; every T# has its Test cases row and captured data
- [ ] Every changed file maps to an in-scope item; out-of-scope discoveries went to PARKED.md
- [ ] New files follow the rules strictly; changes to existing files follow the file's conventions; each step's evidence has its Rules check
- [ ] No standards finding was waived without the user; PRE-EXISTING findings are in PARKED.md
- [ ] No secrets, connect strings or environment-specific paths are hardcoded
- [ ] Assumptions made while coding are in ASSUMPTIONS.md; any uncommitted work found on resume was kept or discarded by the user's choice
