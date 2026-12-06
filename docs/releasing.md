# Release and dashboard capture

The first planned release is v0.1.0, an experimental prerelease rather than a production-ready system.

A maintainer can run the [Publish GraphOps 0.1.0 workflow](https://github.com/Piyush-tech-eng/graphhacks/actions/workflows/release.yml) on main. It runs the fixture-mode tests, builds Python distributions, reproduces the synthetic evaluations, captures a real browser screenshot of the dashboard, and publishes the versioned GitHub prerelease with those assets. It fails rather than overwriting an existing release. The workflow needs GitHub Actions enabled and permission for its repository token to create releases.

To capture a real screenshot locally, install the package and browser tooling:

```bash
python -m pip install -e ".[dev]" playwright
python -m playwright install chromium
python -m uvicorn graphops.api:app --host 127.0.0.1 --port 8000
```

In another terminal:

```bash
python scripts/capture_dashboard.py --output artifacts/dashboard.png
```

The script selects the synthetic database-pool scenario, starts an investigation, runs to the recovery proposal and captures the approval-gated dashboard without approving or executing a recovery. The release page will contain the resulting screenshot after the workflow succeeds. No generated mock screenshot is presented as an actual application capture.
