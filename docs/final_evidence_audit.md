# Shajgoj ST421 evidence audit

## Verified recovery

| Evidence | Recovery outcome |
| --- | --- |
| Integrated live Playwright | 5/5 passed, including guest bag insertion |
| VAmPI GET / | HTTP 200, JSON identity verified, 27.195 ms |
| Passive ZAP 2.17.1 | 5 unique rules, 9 instances and 3 corroborated header observations |
| Locust formal | 37 requests, zero failures, 1.235 req/s, p50 5 ms, p95 9 ms, p99 9 ms |

One historical phase is now complete against its bounded technical scope. Nine remain partial because of the original project criteria and academic evidence gaps. See the current [phase tracker](phase_tracker.md). The retained inventory below describes the earlier audit snapshot.

- [Live JSON](../results/SHAJGOJ-LIVE/RECOVERY-RUN-01/live.json)
- [API JSON](../results/LOCAL-API/RECOVERY-RUN-01/result.json)
- [ZAP JSON](../results/LOCAL-ZAP/RECOVERY-RUN-01/zap.json)
- [Formal Locust CSV](../results/LOCAL-PERFORMANCE/FORMAL-01/locust_stats.csv)

## Earlier audit snapshot

The audit checked the ten phase commits and the archived evidence at the published snapshot below. Eight phases are partial and two are blocked. The ten commits represent the available work.

| Evidence category | Verified outcome |
|---|---|
| Live browser ledger | Five checks passed and one was partial. Two failed attempts and one blocked standalone probe are separate ledger entries. An integrated automated live suite remains unverified. |
| Deterministic fixture runs | RUN-01 and RUN-02 each passed 12 of 12 scenarios and 50 of 50 steps. JSON, JUnit and run manifests agree. |
| Assertion mutation | The BDT 599 expectation failed against the observed BDT 598. Restoring BDT 598 passed. |
| API | One localhost socket attempt was blocked before an HTTP response. |
| ZAP and Locust | No measured local scan or workload results were available. |
| AI review | Eleven distinct documented items. Five Correct, one Partly correct and five Not verifiable. |
| Report structure | All 54 headings supplied in the execution brief are present in the existing draft, with evidence gaps tracked separately. |

Both formal run manifests name the historical starter HEAD and identify the tested working-tree source by SHA-256. The later phase commits package results and source. They are not the historical execution revisions.

## Commit-pinned evidence

- [Audited repository snapshot](https://github.com/Trisha-SWE/Ai-assist-testting-with-shajgoj/commit/65530ba4123d9ce8009405509e27ad3c823d3f0a)
- [Requirements and acceptance criteria](https://github.com/Trisha-SWE/Ai-assist-testting-with-shajgoj/blob/65530ba4123d9ce8009405509e27ad3c823d3f0a/docs/requirements.md)
- [Traceability matrix](https://github.com/Trisha-SWE/Ai-assist-testting-with-shajgoj/blob/65530ba4123d9ce8009405509e27ad3c823d3f0a/docs/traceability.csv)
- [Test design](https://github.com/Trisha-SWE/Ai-assist-testting-with-shajgoj/blob/65530ba4123d9ce8009405509e27ad3c823d3f0a/docs/test_cases.md)
- [Live browser ledger](https://github.com/Trisha-SWE/Ai-assist-testting-with-shajgoj/blob/65530ba4123d9ce8009405509e27ad3c823d3f0a/results/SHAJGOJ-LIVE/browser_checks.csv)
- [Fixture source](https://github.com/Trisha-SWE/Ai-assist-testting-with-shajgoj/blob/65530ba4123d9ce8009405509e27ad3c823d3f0a/features/fixture.feature)
- [Browser page objects](https://github.com/Trisha-SWE/Ai-assist-testting-with-shajgoj/blob/65530ba4123d9ce8009405509e27ad3c823d3f0a/automation/pages.py)
- [RUN-01 JSON](https://github.com/Trisha-SWE/Ai-assist-testting-with-shajgoj/blob/65530ba4123d9ce8009405509e27ad3c823d3f0a/results/RUN-01/behave.json)
- [RUN-01 JUnit](https://github.com/Trisha-SWE/Ai-assist-testting-with-shajgoj/blob/65530ba4123d9ce8009405509e27ad3c823d3f0a/results/RUN-01/junit/TESTS-fixture.xml)
- [RUN-02 JSON](https://github.com/Trisha-SWE/Ai-assist-testting-with-shajgoj/blob/65530ba4123d9ce8009405509e27ad3c823d3f0a/results/RUN-02/behave.json)
- [RUN-02 JUnit](https://github.com/Trisha-SWE/Ai-assist-testting-with-shajgoj/blob/65530ba4123d9ce8009405509e27ad3c823d3f0a/results/RUN-02/junit/TESTS-fixture.xml)
- [Mutation failure](https://github.com/Trisha-SWE/Ai-assist-testting-with-shajgoj/blob/65530ba4123d9ce8009405509e27ad3c823d3f0a/reviews/test-the-test/mutated/behave.json)
- [Restoration pass](https://github.com/Trisha-SWE/Ai-assist-testting-with-shajgoj/blob/65530ba4123d9ce8009405509e27ad3c823d3f0a/reviews/test-the-test/restored/behave.json)
- [Code-review prompt and output](https://github.com/Trisha-SWE/Ai-assist-testting-with-shajgoj/blob/65530ba4123d9ce8009405509e27ad3c823d3f0a/reviews/code_review.md)
- [Code correction record](https://github.com/Trisha-SWE/Ai-assist-testting-with-shajgoj/blob/65530ba4123d9ce8009405509e27ad3c823d3f0a/reviews/fix_log.md)
- [Conceptual threat model](https://github.com/Trisha-SWE/Ai-assist-testting-with-shajgoj/blob/65530ba4123d9ce8009405509e27ad3c823d3f0a/security/threat_model.md)
- [Editable DFD](https://github.com/Trisha-SWE/Ai-assist-testting-with-shajgoj/blob/65530ba4123d9ce8009405509e27ad3c823d3f0a/report/diagrams/conceptual_dfd.dot)
- [Blocked API attempt](https://github.com/Trisha-SWE/Ai-assist-testting-with-shajgoj/blob/65530ba4123d9ce8009405509e27ad3c823d3f0a/results/LOCAL-API/result.json)
- [ZAP status](https://github.com/Trisha-SWE/Ai-assist-testting-with-shajgoj/blob/65530ba4123d9ce8009405509e27ad3c823d3f0a/security/zap_analysis.md)
- [Locust scope and status](https://github.com/Trisha-SWE/Ai-assist-testting-with-shajgoj/blob/65530ba4123d9ce8009405509e27ad3c823d3f0a/performance/analysis.md)
- [Individual phase commits](https://github.com/Trisha-SWE/Ai-assist-testting-with-shajgoj/blob/65530ba4123d9ce8009405509e27ad3c823d3f0a/docs/phase_tracker.md)
