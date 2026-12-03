"""Rules for the isolated fixture catalogue and shopping bag."""
from decimal import Decimal, ROUND_HALF_UP
import json
from pathlib import Path

CATALOGUE = Path(__file__).resolve().parents[1] / "fixtures" / "catalogue.json"


def catalogue():
    return json.loads(CATALOGUE.read_text(encoding="utf-8"), parse_int=Decimal)


def search(products, query):
    needle = query.strip().casefold()
    return [item for item in products if needle in item["name"].casefold()]


def discount(item):
    saving = item["original"] - item["selling"]
    if item["original"] <= 0 or item["selling"] < 0 or saving < 0:
        raise ValueError("Discount requires a positive original price and a valid selling price")
    percent = (saving * 100 / item["original"]).quantize(Decimal("1"), ROUND_HALF_UP)
    return saving, percent


class Catalogue:
    def __init__(self):
        self.items = catalogue()
        self.filters = {}

    def listing(self, *, query="", descending=False, basis="selling"):
        items = search(self.items, query)
        if "category" in self.filters:
            items = [item for item in items if item["category"] == self.filters["category"]]
        if "brand" in self.filters:
            items = [item for item in items if item["brand"] == self.filters["brand"]]
        if "price" in self.filters:
            low, high = self.filters["price"]
            items = [item for item in items if low <= item[basis] <= high]
        return sorted(items, key=lambda item: item["selling"], reverse=descending)


class Bag:
    def __init__(self, items):
        self.items = {item["id"]: item for item in items}
        self.lines = {}

    def add(self, sku):
        if self.items[sku]["stock"] > self.lines.get(sku, 0):
            self.lines[sku] = self.lines.get(sku, 0) + 1

    def decrement(self, sku):
        self.lines[sku] = max(1, self.lines[sku] - 1)

    def remove(self, sku):
        del self.lines[sku]

    def subtotal(self, brand=None):
        return sum(
            (self.items[sku]["selling"] * quantity for sku, quantity in self.lines.items()
             if brand is None or self.items[sku]["brand"] == brand), Decimal(0)
        )

    def shortfall(self, brand, threshold):
        return max(Decimal(0), threshold - self.subtotal(brand))

    def snapshot(self):
        return json.dumps(self.lines)

    def restore(self, snapshot):
        lines = json.loads(snapshot)
        if not isinstance(lines, dict) or any(
            sku not in self.items or type(quantity) is not int
            or not 1 <= quantity <= self.items[sku]["stock"]
            for sku, quantity in lines.items()
        ):
            raise ValueError("Invalid fixture bag snapshot")
        self.lines = lines
