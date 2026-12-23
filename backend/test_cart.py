from cart_service import add_to_cart, view_cart

user_id = "user_001"
diet = "veg"
allergens = ["peanuts"]

print("Adding dish to cart...")

result = add_to_cart(
    user_id=user_id,
    dish_id="D0004",
    diet=diet,
    allergens=allergens,
    quantity=2
)

print(result)

print("\nViewing cart...")
cart = view_cart(user_id)

print(cart)

print("\nTesting another user's cart...")
print(view_cart("user_002"))