from decimal import Decimal
from behave import then, when

from automation.model import Bag, discount


@when('I add {sku}')
def add(context, sku):
    context.bag.add(sku)


@when('I decrement {sku}')
def decrement(context, sku):
    context.bag.decrement(sku)


@when('I remove {sku} from the bag')
def remove(context, sku):
    context.bag.remove(sku)


@when('I restore the bag from its saved snapshot')
def restore(context):
    snapshot = context.bag.snapshot()
    context.bag = Bag(context.catalogue.items)
    context.bag.restore(snapshot)


@then('{sku} quantity is {quantity:d}')
def quantity_is(context, sku, quantity):
    assert context.bag.lines.get(sku, 0) == quantity


@then('the bag total is {amount:d} BDT')
def total(context, amount):
    actual = context.bag.subtotal()
    assert actual == Decimal(amount), f"Expected BDT {amount}, observed BDT {actual}"


@then('the bag is empty')
def bag_empty(context):
    assert context.bag.lines == {}


@then('Swiss Beauty has {amount:d} BDT remaining to the 999 BDT threshold')
def shortfall(context, amount):
    assert context.bag.shortfall("Swiss Beauty", Decimal(999)) == Decimal(amount)


@then('{sku} saves {amount:d} BDT at {percent:d} percent')
def displayed_discount(context, sku, amount, percent):
    assert discount(context.bag.items[sku]) == (Decimal(amount), Decimal(percent))
