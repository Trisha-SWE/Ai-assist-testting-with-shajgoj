from behave import given, then, when
from decimal import Decimal


@given('the active price range is {low:d} to {high:d}')
def set_range(context, low, high):
    context.catalogue.filters["price"] = (Decimal(low), Decimal(high))


@given('the active brand is "{brand}"')
def set_brand(context, brand):
    context.catalogue.filters["brand"] = brand


@given('the active category is "{category}"')
def set_category(context, category):
    context.catalogue.filters["category"] = category


@when('I search for "{query}"')
def search(context, query):
    context.result = context.catalogue.listing(query=query)


@when('I submit blank search')
def blank_search(context):
    context.result = context.catalogue.listing(query="  ")


@when('I list products using {basis} price')
def list_products(context, basis):
    context.result = context.catalogue.listing(basis=basis)


@when('I sort descending')
def sort_descending(context):
    context.result = context.catalogue.listing(descending=True)


@when('I remove the price filter')
def remove_price(context):
    del context.catalogue.filters["price"]


@when('I clear all filters')
def clear_filters(context):
    context.catalogue.filters.clear()


@then('the matching product IDs are "{expected}"')
def product_ids(context, expected):
    assert [item["id"] for item in context.result] == expected.split()


@then('the page model has no matching products')
def no_match(context):
    assert not context.result


@then('the selling prices are "{expected}"')
def selling_prices(context, expected):
    assert [item["selling"] for item in context.result] == list(map(Decimal, expected.split()))
