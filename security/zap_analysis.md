# Local VAmPI passive ZAP recovery

ZAP 2.17.1 ran with an API key, a fresh home directory, and a proxy bound to 127.0.0.1:8099. Scope included only the VAmPI origin at 127.0.0.1:5000. Three manual read-only GET requests went through the proxy: /, /openapi.json and /ui/. All returned HTTP 200. No active scanning or spidering was invoked. The passive queue reached zero on three consecutive polls. The ZAP session was shut down after reporting.

| Risk | Unique rules | Instances |
| --- | ---: | ---: |
| High | 0 | 0 |
| Medium | 2 | 2 |
| Low | 2 | 6 |
| Informational | 1 | 1 |
| Total | 5 | 9 |

Instance confidence: 4 High and 5 Medium. The following three rule signals were independently corroborated. They concern local response headers; no exploitability test was performed.

| Rule | Finding | Risk | Confidence | Path | Verification | Direct observation | Recommended mitigation |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 10038 | Content Security Policy (CSP) Header Not Set | Medium | High | /ui/ | Independent direct read-only GET | No Content-Security-Policy on the repeat HTML response | Deploy a tailored CSP for the documentation UI. |
| 10020 | Missing Anti-clickjacking Header | Medium | Medium | /ui/ | Independent direct read-only GET | Neither X-Frame-Options nor a CSP frame-ancestors policy on the repeat response | Apply frame-ancestors or an appropriate X-Frame-Options policy. |
| 10036 | Server Leaks Version Information via "Server" HTTP Response Header Field | Low | High | / | Independent direct read-only GET | Server response exposed Werkzeug/2.2.3 Python/3.11.18 | Remove implementation versions from externally exposed Server headers. |

A remaining low-risk rule concerns absent X-Content-Type-Options, and the informational rule identified a modern web application. These two rules were not selected for the formal three-finding corroboration.

[Native HTML](../results/LOCAL-ZAP/RECOVERY-RUN-01/zap.html) · [Native JSON](../results/LOCAL-ZAP/RECOVERY-RUN-01/zap.json) · [Scope and direct-response record](../results/LOCAL-ZAP/RECOVERY-RUN-01/scan.json)
