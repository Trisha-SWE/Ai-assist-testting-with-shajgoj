# AI-Assisted End-to-End Software Testing of Shajgoj Bangladesh

ST421 · Daffodil International University · Fall 2026

The project covers catalogue discovery, product details and the guest shopping bag. See [scope](docs/project_scope.md), [phase tracker](docs/phase_tracker.md) and [evidence index](docs/evidence_index.csv).

From the project directory, create a Python environment and install `requirements.txt`. Run `python run.py results/NEW-RUN` to archive the offline Behave suite. Use a fresh archive path per run. The actual baseline and regression are under `results/RUN-01` and `results/RUN-02`.

The live browser check record is in `results/SHAJGOJ-LIVE/browser_checks.csv`. The private review package is stored in the local workspace.

Recovery results are documented in [the API summary](report/api_summary.md), [the passive ZAP analysis](security/zap_analysis.md), [the Locust analysis](performance/analysis.md), and [the integrated storefront run](report/live_recovery.md). The original fixture and browser archives remain available.
