# Contributing to GraphOps

Thanks for helping build an evidence-first, graph-guided incident investigation framework. GraphOps is an early-stage, synthetic-data demo; it is not an autonomous production remediation system.

## Where to start

Read the [README](README.md), [architecture](docs/architecture.md), [roadmap](ROADMAP.md) and [security policy](SECURITY.md). Useful first contributions include additional synthetic incident fixtures, routing counterexamples, test coverage, documentation, accessibility improvements and benchmark methodology. Open an issue to discuss substantial design changes before implementation. Report security-sensitive issues privately, as described in SECURITY.md.

## Development setup

Fork the repository, clone your fork, create a branch and use Python 3.11 or 3.12. From the repository root:

```bash
python -m venv .venv
# POSIX:
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
python -m uvicorn graphops.api:app --reload
```

The dashboard is served at http://127.0.0.1:8000. No external graph database is needed for the fixture-mode tests.

## Checks before submitting

```bash
python -m pytest -q
python -m unittest discover -s tests -v
node --check src/graphops/static/app.js
node tests/test_ui_state.js
python scripts/run_benchmark.py
python scripts/run_catalog_evaluation.py
```

For optional FalkorDB integration, run `docker compose up -d`, then `python scripts/seed_falkordb.py` against the **local disposable instance**. Set `GRAPHOPS_RUN_FALKORDB_TESTS=1` and `FALKORDB_ENABLED=true` before running `python -m pytest tests/test_falkordb_integration.py -q`. The seed script resets its named tenant graphs. Never point it at a production database.

## Contribution guidelines

- Keep changes small, documented, and covered by deterministic tests.
- Add negative cases when modifying routing, evidence validation, graph scope, approval or simulation.
- Preserve the distinction between missing evidence and evidence of health.
- Keep tenant graph traversal scoped; never treat incomplete graph impact as zero impact.
- Keep recovery simulation fixture-only. No production credentials, shell execution, or live remediation endpoints.
- Use synthetic or explicitly redistributable data. Do not commit tokens, logs containing personal data, local audit databases, or confidential topology.
- For benchmark changes, document tasks, seeds, baselines, budgets and limitations; report failures as well as successes.
- Review and test AI-assisted changes before submission; disclose material AI assistance in the PR when relevant.

## Pull requests

Describe the motivation, scope, validation commands/results, safety implications and any limitations. Include screenshots for visual changes and update the README or architecture notes when behavior changes. Keep CI green, respond to review, and be respectful. Contributions are made under the repository's [MIT license](LICENSE); submit only material you are authorized to contribute.
