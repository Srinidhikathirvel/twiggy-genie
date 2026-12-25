import os
from mcp.server.mcpserver import MCPServer

mcp = MCPServer(
    name="Twiggy Genie",
    instructions="Order food from restaurants using Twiggy Genie."
)


@mcp.tool()
def create_test_user(
    diet: str = "veg",
    allergens: list[str] = None,
    city: str = "Chennai",
    address: str = "Anna Nagar",
    budget: int = 500
):
    """Create a test user for MCP operations."""
    from .user_service import create_user

    return create_user(
        diet=diet,
        allergens=allergens or [],
        city=city,
        address=address,
        budget=budget
    )


@mcp.tool()
def search_restaurants(city: str = None, cuisine: str = None):
    """Search restaurants by city and cuisine."""
    from .restaurant_service import search_restaurants as search
    return search(city=city, cuisine=cuisine)


@mcp.tool()
def get_menu(restaurant_id: str):
    """Get all dishes available at a restaurant."""
    from .menu_service import get_menu as fetch_menu
    return fetch_menu(restaurant_id)


@mcp.tool()
def add_to_cart(
    user_id: str,
    dish_id: str,
    diet: str,
    allergens: list[str],
    quantity: int = 1
):
    """Add a safe dish to the user's cart."""
    from .cart_service import add_to_cart as add
    return add(user_id, dish_id, diet, allergens, quantity)


@mcp.tool()
def view_cart(user_id: str):
    """View the user's shopping cart."""
    from .cart_service import view_cart as view
    return view(user_id)


@mcp.tool()
def preview_order(user_id: str):
    """Preview the order and generate a confirmation ID."""
    from .order_service import preview_order as preview
    return preview(user_id)


@mcp.tool()
def place_order(
    user_id: str,
    confirmation_id: str,
    confirm_high_value: bool = False
):
    """Place an order using a valid confirmation ID."""
    from .order_service import place_order as place
    return place(user_id, confirmation_id, confirm_high_value)


@mcp.tool()
def track_order(user_id: str, order_id: str):
    """Track an existing order."""
    from .order_service import track_order as track
    return track(user_id, order_id)


@mcp.tool()
def cancel_order(user_id: str, order_id: str):
    """Cancel an eligible order."""
    from .order_service import cancel_order as cancel
    return cancel(user_id, order_id)


if __name__ == "__main__":
    mcp.run(
        transport="streamable-http",
        host="0.0.0.0",
        port=int(os.environ.get("PORT", "8001")),
        stateless_http=True,
        json_response=True
    )
