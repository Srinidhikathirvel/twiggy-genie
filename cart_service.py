from .data_loader import load_dishes
from .safety_service import is_dish_safe

# Each user's cart is stored separately
user_carts = {}


def add_to_cart(user_id, dish_id, diet, allergens, quantity=1):
    dishes = load_dishes()

    dish = next(
        (item for item in dishes if item["id"] == dish_id),
        None
    )

    if dish is None:
        return {"success": False, "message": "Dish not found"}

    if not is_dish_safe(dish, diet, allergens):
        return {
            "success": False,
            "message": "This dish does not match your diet or allergen restrictions"
        }

    if quantity < 1:
        return {"success": False, "message": "Quantity must be at least 1"}

    cart = user_carts.setdefault(user_id, {})

    if dish_id in cart:
        cart[dish_id]["quantity"] += quantity
    else:
        cart[dish_id] = {
            "dish_id": dish_id,
            "name": dish["name"],
            "price": dish["price"],
            "quantity": quantity,
            "restaurant_id": dish["restaurant_id"]
        }

    return {
        "success": True,
        "message": "Dish added to cart",
        "cart": list(cart.values())
    }


def view_cart(user_id):
    cart = user_carts.get(user_id, {})
    items = list(cart.values())

    total = sum(
        item["price"] * item["quantity"]
        for item in items
    )

    return {
        "items": items,
        "total": total,
        "item_count": sum(item["quantity"] for item in items)
    }


def remove_from_cart(user_id, dish_id):
    cart = user_carts.get(user_id, {})

    if dish_id not in cart:
        return {"success": False, "message": "Dish not found in cart"}

    del cart[dish_id]

    return {
        "success": True,
        "message": "Dish removed from cart",
        "cart": list(cart.values())
    }