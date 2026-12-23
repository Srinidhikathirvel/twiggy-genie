
from .data_loader import load_dishes


def get_menu(restaurant_id):
    dishes = load_dishes()

    menu = [
        dish for dish in dishes
        if dish["restaurant_id"] == restaurant_id
    ]

    return menu


def search_dishes(
    restaurant_id=None,
    veg_type=None,
    max_price=None,
    max_spice_level=None
):
    dishes = load_dishes()
    results = []

    for dish in dishes:

        if restaurant_id and dish["restaurant_id"] != restaurant_id:
            continue

        if veg_type and dish["veg_type"] != veg_type:
            continue

        if max_price is not None and dish["price"] > max_price:
            continue

        if max_spice_level is not None:
            if dish["spice_level"] > max_spice_level:
                continue

        results.append(dish)

    return results
