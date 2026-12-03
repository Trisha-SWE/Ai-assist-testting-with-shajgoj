# Defensive checks

| ID | Method | Expected evidence |
|---|---|---|
| SR-01 | Compare two fresh guest contexts and their own session state in approved testing | Independent bags |
| SR-02 | Compare approved current price and quantity states using normal bag operations | Consistent displayed arithmetic |
| SR-03 | Review audit-event requirements and a synthetic review record with the system owner | Actor, action and timestamp captured |
| SR-04 | Inspect archived evidence before publication | No personal identifiers or credentials |
| SR-05 | Measure read-only response stability with a bounded workload on the local lab | Error and latency profile |
| SR-06 | Review the authorized role matrix and existing access-control tests with the owner | Shopper and moderator capabilities defined separately |
