
from restaurant_service import search_restaurants

restaurants = search_restaurants(city="Chennai")

print("Chennai Restaurants Found:", len(restaurants))

for restaurant in restaurants[:5]:
    print(
        restaurant["id"],
        restaurant["name"],
        restaurant["rating"]
    )
