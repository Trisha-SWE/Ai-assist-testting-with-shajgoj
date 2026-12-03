# Recommended review decisions

| # | AI item | How I checked it | Verdict | Evidence | Action taken |
|---|---|---|---|---|---|
| 1 | Guard discount inputs | Read the arithmetic and tested invalid inputs | Correct | model.py | Recommend accepting the guard |
| 2 | Validate restored bag state | Checked malformed snapshots and retained valid state | Correct | model.py | Recommend accepting atomic restore |
| 3 | Include actual basket total in failure | Ran the mutated scenario | Correct | test-the-test/mutated | Recommend accepting diagnostic |

These are AI-assisted recommendations. Student approval is pending.
