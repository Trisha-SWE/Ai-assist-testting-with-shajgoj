# Conceptual threat model

The public browser handles catalogue navigation, product and review displays, and a guest bag. HTTPS crosses the conceptual shopper-to-storefront trust boundary. The service and storage descriptions in the DFD are inferred from public behavior. A separate QA workstation stores restricted evidence and hosts the independent lab when provisioned.

## Human-first notes

The brief supplies shopper observations. A student-authored threat list was unavailable. The following entries are AI-generated candidate threats inferred from those interactions.

## STRIDE prompt and response

Prompt: Use the observed Shajgoj browser flows and label every inferred component. Propose one defensive concern per STRIDE category, covering guest bag, browse and review behavior, and test evidence. Rate plausible impact and likelihood without claiming confirmed vulnerabilities.

| STRIDE | AI response | Likelihood | Impact | Risk |
|---|---|---|---|---|
| Spoofing | A guest session could be confused with another shopper session | 2 | 3 | 6 |
| Tampering | Price or quantity state could drift across catalogue and bag views | 2 | 3 | 6 |
| Repudiation | Review submission records may lack sufficient actor and time context | 2 | 2 | 4 |
| Information disclosure | Guest evidence captures could include unrelated session information | 2 | 3 | 6 |
| Denial of service | Slow catalogue paths could interrupt search and bag management | 2 | 2 | 4 |
| Elevation of privilege | A shopper role could be granted moderation capabilities by mistake | 1 | 3 | 3 |

Likelihood uses 1 for limited exposure, 2 for a plausible ordinary path and 3 for frequently exposed behavior. Impact uses 1 for minor disruption, 2 for recoverable customer or workflow harm and 3 for material privacy, integrity or role impact. Product is the risk score. Review scores 6–9 first, then 3–5, then 1–2. Ratings are provisional.

| # | AI item | How I checked it | Verdict | Evidence | Action taken |
|---|---|---|---|---|---|
| 1 | Guest session concerns | Compared to guest bag behavior in the brief | Not verifiable | Historical F03 narrative | Keep as a defensive design candidate |
| 2 | Review role boundary | Checked the observed review form and evidence limitations | Not verifiable | Historical F02 narrative | Request role policy and access tests in an approved environment |
| 3 | Test evidence boundary | Checked private/public artifact separation | Correct | .gitignore and local evidence plan | Store raw evidence privately |
