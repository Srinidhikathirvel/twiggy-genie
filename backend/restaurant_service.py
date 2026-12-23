
from .data_loader import load_restaurants


def search_restaurants(
    city=None,
    cuisine=None,
    min_rating=None,
    is_open=True,
    max_price_band=None
):
    restaurants = load_restaurants()
    results = []

    for restaurant in restaurants:

        # City filter
        if city and restaurant["city"].lower() != city.lower():
            continue

        # Cuisine filter
        if cuisine:
            restaurant_cuisine = restaurant["cuisine"]

            if cuisine.lower() not in str(restaurant_cuisine).lower():
                continue

        # Rating filter
        if min_rating is not None:
            if restaurant["rating"] < min_rating:
                continue

        # Availability filter
        if is_open and not restaurant["is_open"]:
            continue

        # Price filter
        if max_price_band is not None:
            if restaurant["price_band"] > max_price_band:
                continue

        results.append(restaurant)

    return results
