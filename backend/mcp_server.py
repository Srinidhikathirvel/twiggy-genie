import os
from mcp.server.mcpserver import MCPServer, Context

def authenticate_user(ctx: Context):
    from .user_service import get_user_by_token

    headers = ctx.headers or {}
    authorization = (
        headers.get("authorization")
        or headers.get("Authorization")
        or ""
   )

    if not authorization.startswith("Bearer "):
        raise ValueError("Bearer token required")

    token = authorization.split(" ", 1)[1]
    profile = get_user_by_token(token)

    if profile is None:
        raise ValueError("Invalid or expired token")

    return profile

mcp = MCPServer(
    name="Twiggy Genie",
    instructions="Order food from restaurants using Twiggy Genie."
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
    dish_id: str,
    ctx: Context,
    quantity: int = 1
):
    """Add a safe dish to the authenticated user's cart."""
    from .cart_service import add_to_cart as add

    profile = authenticate_user(ctx)

    return add(
        profile["user_id"],
        dish_id,
        profile["diet"],
        profile["allergens"],
        quantity
    )


@mcp.tool()
def view_cart(ctx: Context):
    """View the authenticated user's shopping cart."""
    from .cart_service import view_cart as view

    profile = authenticate_user(ctx)

    return view(profile["user_id"])


@mcp.tool()
def preview_order(ctx: Context):
    """Preview the authenticated user's order and generate a confirmation ID."""
    from .order_service import preview_order as preview

    profile = authenticate_user(ctx)

    return preview(profile["user_id"])


@mcp.tool()
def place_order(
    confirmation_id: str,
    ctx: Context,
    confirm_high_value: bool = False
):
    """Place an order for the authenticated user using a valid confirmation ID."""
    from .order_service import place_order as place

    profile = authenticate_user(ctx)

    return place(
        profile["user_id"],
        confirmation_id,
        confirm_high_value
    )


@mcp.tool()
def track_order(order_id: str, ctx: Context):
    """Track an order belonging to the authenticated user."""
    from .order_service import track_order as track

    profile = authenticate_user(ctx)

    return track(profile["user_id"], order_id)


@mcp.tool()
def cancel_order(order_id: str, ctx: Context):
    """Cancel an eligible order belonging to the authenticated user."""
    from .order_service import cancel_order as cancel

    profile = authenticate_user(ctx)

    return cancel(profile["user_id"], order_id)


if __name__ == "__main__":
    mcp.run(
        transport="streamable-http",
        host="0.0.0.0",
        port=int(os.environ.get("PORT", "8001")),
        stateless_http=True,
        json_response=True
    )
