
from .data_loader import load_dishes
from .safety_service import check_allergens

dishes = load_dishes()

peanut_dish = next(
    dish for dish in dishes
    if dish["id"] == "D0010"
)

plain_dish = next(
    dish for dish in dishes
    if dish["id"] == "D0005"
)

print("D0010 allergens:", peanut_dish["allergens"])

print(
    "D0010 safe for peanuts-allergic user:",
    check_allergens(peanut_dish, ["peanuts"])
)

print(
    "D0005 safe for peanuts-allergic user:",
    check_allergens(plain_dish, ["peanuts"])
)
