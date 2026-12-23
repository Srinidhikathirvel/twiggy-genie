
def check_diet(dish, diet):
    veg_type = dish["veg_type"].lower()

    if diet == "veg":
        return veg_type == "veg"

    elif diet == "jain":
        return (
            veg_type == "veg"
            and dish["jain_friendly"] is True
        )

    elif diet == "eggetarian":
        return veg_type in ["veg", "egg"]

    elif diet == "nonveg":
        return True

    return False


def check_allergens(dish, user_allergens):
    dish_allergens = dish.get("allergens", [])

    if isinstance(dish_allergens, str):
        dish_allergens = dish_allergens.split(";")

    dish_allergens = {
        item.strip().lower()
        for item in dish_allergens
    }

    user_allergens = {
        item.strip().lower()
        for item in user_allergens
    }

    aliases = {
        "peanut": "peanuts",
        "tree nut": "tree_nut",
        "treenut": "tree_nut"
    }

    dish_allergens = {
        aliases.get(item, item)
        for item in dish_allergens
    }

    user_allergens = {
        aliases.get(item, item)
        for item in user_allergens
    }

    return dish_allergens.isdisjoint(user_allergens)


def is_dish_safe(dish, diet, allergens):
    diet_safe = check_diet(dish, diet)
    allergy_safe = check_allergens(dish, allergens)

    return diet_safe and allergy_safe
