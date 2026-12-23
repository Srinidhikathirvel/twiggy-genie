
from backend.user_service import create_user
from backend.cart_service import add_to_cart
from backend.order_service import preview_order, place_order, track_order, cancel_order

# Create a test user
user = create_user(
    diet="veg",
    allergens=["peanuts"],
    city="Chennai",
    address="Anna Nagar",
    budget=500
)

user_id = user["user_id"]

# Add a safe dish to cart
print("Adding dish to cart...")
print(add_to_cart(
    user_id=user_id,
    dish_id="D0004",
    diet="veg",
    allergens=["peanuts"],
    quantity=1
))

# Preview order
print("\nPreviewing order...")
preview = preview_order(user_id)
print(preview)

# Place order only if preview succeeds
if preview["success"]:
    confirmation_id = preview["confirmation_id"]

    print("\nPlacing order...")
    result = place_order(user_id, confirmation_id)
    print(result)

    if result["success"]:
        order_id = result["order"]["order_id"]

        print("\nTracking order...")
        print(track_order(user_id, order_id))

        print("\nCancelling order...")
        print(cancel_order(user_id, order_id))
