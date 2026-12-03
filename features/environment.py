from automation.model import Bag, Catalogue


def before_scenario(context, scenario):
    context.catalogue = Catalogue()
    context.bag = Bag(context.catalogue.items)
