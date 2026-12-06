"""Capture the real, fixture-backed dashboard for release documentation."""
from __future__ import annotations

import argparse
from pathlib import Path

from playwright.sync_api import sync_playwright


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--url", default="http://127.0.0.1:8000")
    parser.add_argument("--output", type=Path, default=Path("artifacts/dashboard.png"))
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        page = browser.new_page(viewport={"width": 1440, "height": 1000}, device_scale_factor=1)
        page.goto(args.url, wait_until="networkidle")
        page.locator("#scenario").select_option("db-pool-exhaustion")
        page.locator("#start").click()
        page.locator("#workspace").wait_for(state="visible")
        page.locator("#run").click()
        page.locator('#plan [data-action="approve"]').wait_for(state="visible", timeout=30000)
        page.screenshot(path=str(args.output), full_page=True, animations="disabled")
        browser.close()


if __name__ == "__main__":
    main()
