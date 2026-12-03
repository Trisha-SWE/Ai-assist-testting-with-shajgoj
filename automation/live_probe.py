"""Record a bounded, ordinary storefront navigation in an isolated context."""
import json
from datetime import datetime
from pathlib import Path

from playwright.sync_api import Error, sync_playwright

DEST = Path("results/SHAJGOJ-LIVE/probe.json")
ORIGIN = "https://shop.shajgoj.com/"


def main():
    record = {"target": ORIGIN, "start": datetime.now().astimezone().isoformat()}
    try:
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(channel="msedge")
            with browser.new_context() as context:
                page = context.new_page()
                response = page.goto(ORIGIN, wait_until="domcontentloaded", timeout=25000)
                record["http_status"] = response.status
                title = page.title()
                record["title"] = title
                if response.status >= 400 or any(
                    signal in title.lower() for signal in ("access denied", "just a moment", "verify")
                ):
                    record.update(outcome="blocked", reason="Access restriction or protective challenge")
                else:
                    record.update(outcome="navigation observed")
    except Error as error:
        record.update(outcome="blocked", reason=str(error).splitlines()[0])
    record["end"] = datetime.now().astimezone().isoformat()
    DEST.parent.mkdir(parents=True, exist_ok=True)
    DEST.write_text(json.dumps(record, indent=2), encoding="utf-8")
    print(record)
    return int(record["outcome"] == "blocked")


if __name__ == "__main__":
    raise SystemExit(main())
