
from menu_service import get_menu, search_dishes

# Get menu for restaurant R001
menu = get_menu("R001")

print("Restaurant R001 Menu")
print("Total Dishes:", len(menu))

for dish in menu[:5]:
    print(
        dish["id"],
        dish["name"],
        "₹", dish["price"],
        dish["veg_type"]
    )

print("\nVegetarian dishes under ₹300:")

veg_dishes = search_dishes(
    restaurant_id="R001",
    veg_type="veg",
    max_price=300
)

for dish in veg_dishes[:5]:
    print(dish["id"], dish["name"], "₹", dish["price"])
