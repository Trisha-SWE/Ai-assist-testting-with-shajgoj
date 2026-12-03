# Local VAmPI Locust results

Locust 2.48.0 used the custom shape without CLI traffic overrides. The smoke shape ran one user until its 8-second threshold. The formal shape held one user for five seconds and then two until its 30-second threshold. Both spawn at one user per second. All requests were GET / on the fixed loopback origin with 1–2 seconds of pacing, a three-second timeout and redirects disabled. HTTP status, media type and VAmPI identity were asserted.

| Profile | Requests | Success | Failures | Error rate | Average ms | Min ms | Max ms | p50 ms | p95 ms | p99 ms | RPS | Peak observed users | Process wall s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SMOKE | 6 | 6 | 0 | 0% | 7.466 | 4.523 | 12.686 | 7.0 | 12.0 | 12.0 | 0.867 | 1 | 10.011 |
| FORMAL-01 | 37 | 37 | 0 | 0% | 5.673 | 3.370 | 9.624 | 5.0 | 9.0 | 9.0 | 1.235 | 2 | 31.795 |

Both processes exited 0. Locust rounded histogram percentiles, which explains differences from the maximum raw response time. The small request sample makes the tail percentile descriptive for this exact run. These measurements characterize this local VAmPI setup only.

[Smoke raw CSV](../results/LOCAL-PERFORMANCE/SMOKE/locust_stats.csv) · [Formal raw CSV](../results/LOCAL-PERFORMANCE/FORMAL-01/locust_stats.csv) · [Formal HTML](../results/LOCAL-PERFORMANCE/FORMAL-01/report.html) · [Latency chart derived from CSV](../results/LOCAL-PERFORMANCE/FORMAL-01/latency.svg)
