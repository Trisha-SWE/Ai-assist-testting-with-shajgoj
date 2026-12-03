"""Page objects based on the observed public storefront UI."""
from decimal import Decimal
import re
from urllib.parse import urljoin, urlsplit

from playwright.sync_api import expect

BASE = "https://shop.shajgoj.com/"


def money_values(text):
    return [Decimal(amount.replace(",", "")) for amount in re.findall(r"৳\s*([\d,]+(?:\.\d+)?)", text)]


class Storefront:
    def __init__(self, page):
        self.page = page

    def navigate(self, path=""):
        url = urljoin(BASE, path)
        if urlsplit(url).netloc != urlsplit(BASE).netloc or urlsplit(url).scheme != "https":
            raise ValueError("Storefront page must use the authorized HTTPS origin")
        response = self.page.goto(url, wait_until="domcontentloaded")
        if response is None or response.status >= 400 or re.search(
            "access denied|just a moment|verify you are", self.page.title(), re.I
        ):
            raise RuntimeError("Storefront access restricted")

    def search(self, query):
        search = self.page.get_by_placeholder("Ordinary Niacinamide", exact=True)
        search.fill(query)
        search.press("Enter")
        self.page.wait_for_url(re.compile(r"/shop\?query=" + re.escape(query) + r"(?:&|$)"))

    def skin_category(self):
        self.page.get_by_role("link", name="Skin", exact=True).first.click()
        expect(self.page.get_by_role("heading", name="Skin", exact=True)).to_be_visible()

    def empty_bag(self):
        self.page.get_by_role("button", name="BAG 0", exact=True).click()
        expect(self.page.get_by_text("Your Shopping Bag is Empty", exact=True)).to_be_visible()
        expect(self.page.get_by_role("button", name="START SHOPPING", exact=True)).to_be_visible()
        self.page.get_by_role("button", name="Close Cart", exact=True).click()


class ProductPage:
    def __init__(self, page):
        self.page = page

    def offer(self):
        offer = self.page.get_by_text(re.compile(r"^Save\s*৳")).first
        expect(offer).to_be_visible()
        text = offer.locator("..").inner_text()
        prices = money_values(text)
        percentage = re.search(r"(\d+)\s*%\s*OFF", text)
        if len(prices) != 3 or percentage is None:
            raise AssertionError("Could not identify selling price, original price, savings and discount")
        return (*prices, Decimal(percentage.group(1)))
