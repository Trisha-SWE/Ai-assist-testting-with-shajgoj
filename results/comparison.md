# Comparable fixture runs

| Run | Scenarios passed | Scenarios failed | Steps passed | Exit |
|---|---|---|---|---|
| RUN-01 | 12 | 0 | 50 | 0 |
| RUN-02 | 12 | 0 | 50 | 0 |

Both used the same offline tag and feature file. Differences are the output path and reviewed source changes. The mutation changed BDT 598 to BDT 599, recorded one failed scenario, then restored the original feature and recorded one passed selected scenario. Unselected scenarios in the mutation probe were skipped.
