"""Run a small, serial guest storefront suite and preserve every outcome."""
import argparse
from datetime import datetime
from decimal import Decimal, ROUND_HALF_UP
import json
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import urljoin, urlsplit
import xml.etree.ElementTree as ET

from playwright.sync_api import Error, expect, sync_playwright

from automation.pages import BASE, ProductPage, Storefront, money_values


ITEM = "Dot & Key Vitamin C + E Sunscreen"
ITEM_PATTERN = re.compile(re.escape(ITEM), re.I)
ITEM_PATH = "/product/dot-key-vitamin-c-e-sunscreen-spf-50-pa"
PROTECTION = re.compile(r"access denied|just a moment|verify you are|verify that you are human", re.I)


def valid_search(shop):
    shop.navigate()
    shop.search("sunscreen")
    expect(shop.page.get_by_role("link", name=re.compile("sunscreen", re.I)).filter(
        has=shop.page.locator("img")).first).to_be_visible()


def unknown_search(shop):
    shop.navigate()
    shop.search("xyzabc123")
    expect(shop.page.get_by_text("No results found.", exact=True)).to_be_visible()


def category(shop):
    shop.navigate()
    shop.skin_category()
    assert urlsplit(shop.page.url).path == "/product-category/skin"
    expect(shop.page.locator("a[href*='/product/']").first).to_be_visible()


def product_price(shop):
    shop.navigate()
    shop.search("sunscreen")
    listing = shop.page.get_by_role("link", name=ITEM_PATTERN).first
    expect(listing).to_be_visible()
    prices = money_values(listing.inner_text())
    assert prices, "No listing price captured"
    path = listing.get_attribute("href")
    assert path and urlsplit(urljoin(BASE, path)).path.startswith("/product/")
    shop.navigate(path)
    expect(shop.page.get_by_role("heading", name=ITEM_PATTERN)).to_be_visible()
    selling, original, saving, percentage = ProductPage(shop.page).offer()
    assert selling == prices[-1], f"Listing {prices[-1]} vs detail {selling}"
    assert original - selling == saving
    assert (100 * saving / original).quantize(Decimal(1), ROUND_HALF_UP) == percentage


def guest_bag(shop):
    shop.navigate(ITEM_PATH)
    page = shop.page
    expect(page.get_by_role("heading", name=ITEM_PATTERN)).to_be_visible()
    add = page.get_by_role("button", name="ADD TO CART", exact=True)
    expect(add).to_be_enabled()
    add.click()
    close = page.get_by_role("button", name="Close Cart", exact=True)
    expect(close).to_be_visible()
    item = page.get_by_text(ITEM_PATTERN).filter(visible=True)
    expect(item.first).to_be_visible()
    bag = close.locator("..").locator("..")
    expect(bag.get_by_text(ITEM_PATTERN).first).to_be_visible()
    expect(bag.get_by_text("Your Shopping Bag is Empty", exact=True)).to_have_count(0)


CASES = [
    ("LIVE-01", valid_search), ("LIVE-02", unknown_search), ("LIVE-03", category),
    ("LIVE-04", product_price), ("LIVE-05", guest_bag),
]


def timestamp():
    return datetime.now().astimezone().isoformat()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    args = parser.parse_args()
    args.archive.mkdir(parents=True, exist_ok=False)
    report = {"start": timestamp(), "command": subprocess.list2cmdline([sys.executable, *sys.argv]),
              "target": BASE, "scenarios": []}
    stop = None
    try:
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(channel="chrome", timeout=20000)
            report["browser"] = browser.version
            try:
                for case_id, scenario in CASES:
                    if stop:
                        break
                    result = {"id": case_id, "test": scenario.__name__, "start": timestamp()}
                    report["scenarios"].append(result)
                    with browser.new_context(viewport={"width": 1280, "height": 900}) as context:
                        page = context.new_page()
                        page.set_default_timeout(7500)
                        page.set_default_navigation_timeout(15000)
                        blocked = []

                        def inspect(response):
                            if (response.request.resource_type == "document"
                                    and urlsplit(response.url).netloc == urlsplit(BASE).netloc
                                    and response.status in (401, 403, 429, 503)):
                                blocked.append(response.status)

                        page.on("response", inspect)
                        try:
                            scenario(Storefront(page))
                            result["status"] = "passed"
                        except (AssertionError, Error, RuntimeError) as error:
                            result.update(status="failed", message=str(error))
                        try:
                            title = page.title()
                            challenged = page.locator('iframe[src*="challenges.cloudflare.com"], #challenge-form').count()
                            if blocked or PROTECTION.search(title) or challenged or "access restricted" in result.get("message", "").lower():
                                stop = "Storefront access restriction or protective challenge"
                                result.update(status="blocked", message=stop, http_statuses=blocked)
                            elif urlsplit(page.url).netloc == urlsplit(BASE).netloc:
                                evidence = case_id + ".png"
                                page.screenshot(path=args.archive / evidence, timeout=5000, animations="disabled")
                                result["screenshot"] = evidence
                        except Error as error:
                            result["capture_error"] = str(error).splitlines()[0]
                        result.update(url=page.url, end=timestamp())
            finally:
                browser.close()
    except Error as error:
        stop = str(error)
    selected = {row["id"] for row in report["scenarios"]}
    for case_id, scenario in CASES:
        if case_id not in selected:
            report["scenarios"].append({"id": case_id, "test": scenario.__name__, "status": "blocked",
                                        "message": stop or "Browser unavailable"})
    rows = report["scenarios"]
    report["end"] = timestamp()
    report["exit_code"] = int(any(row["status"] != "passed" for row in rows))
    (args.archive / "live.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    suite = ET.Element("testsuite", name="Shajgoj live", tests=str(len(rows)),
                       failures=str(sum(row["status"] == "failed" for row in rows)),
                       skipped=str(sum(row["status"] == "blocked" for row in rows)))
    for row in rows:
        case = ET.SubElement(suite, "testcase", name=row["test"], classname=row["id"])
        if row["status"] != "passed":
            ET.SubElement(case, "failure" if row["status"] == "failed" else "skipped").text = row.get("message", "")
    ET.ElementTree(suite).write(args.archive / "junit.xml", encoding="utf-8", xml_declaration=True)
    print(", ".join(f'{row["id"]}: {row["status"]}' for row in rows))
    return report["exit_code"]


if __name__ == "__main__":
    raise SystemExit(main())
