
import secrets
from datetime import datetime, timedelta, timezone

from .cart_service import view_cart, user_carts
from .data_loader import load_restaurants, load_dishes
from .user_service import get_user_profile


pending_confirmations = {}
orders = {}

ORDER_STATUSES = [
    "confirmed",
    "preparing",
    "ready",
    "out_for_delivery",
    "delivered"
]


def preview_order(user_id):
    profile = get_user_profile(user_id)

    if profile is None:
        return {"success": False, "message": "User not found"}

    cart = view_cart(user_id)

    if not cart["items"]:
        return {"success": False, "message": "Your cart is empty"}

    restaurant_ids = {
        item["restaurant_id"] for item in cart["items"]
    }

    if len(restaurant_ids) != 1:
        return {
            "success": False,
            "message": "Please order from one restaurant at a time"
        }

    restaurant_id = next(iter(restaurant_ids))

    restaurants = load_restaurants()

    restaurant = next(
        (r for r in restaurants if r["id"] == restaurant_id),
        None
    )

    if restaurant is None or not restaurant["is_open"]:
        return {
            "success": False,
            "message": "Restaurant is currently closed"
        }

    if cart["total"] > profile["budget"]:
        return {
            "success": False,
            "message": "Order exceeds your saved budget",
            "total": cart["total"],
            "budget": profile["budget"]
        }

    confirmation_id = secrets.token_urlsafe(16)

    pending_confirmations[confirmation_id] = {
        "user_id": user_id,
        "cart": cart,
        "restaurant_id": restaurant_id,
        "expires_at": datetime.now(timezone.utc)
        + timedelta(minutes=5)
    }

    return {
        "success": True,
        "confirmation_id": confirmation_id,
        "items": cart["items"],
        "total": cart["total"],
        "message": "Review your order and confirm before placing."
    }


def place_order(user_id, confirmation_id, confirm_high_value=False):
    confirmation = pending_confirmations.get(confirmation_id)

    if confirmation is None:
        return {
            "success": False,
            "message": "Invalid or expired confirmation ID"
        }

    if confirmation["user_id"] != user_id:
        return {
            "success": False,
            "message": "Confirmation does not belong to this user"
        }

    if datetime.now(timezone.utc) > confirmation["expires_at"]:
        del pending_confirmations[confirmation_id]
        return {
            "success": False,
            "message": "Confirmation has expired"
        }

    total = confirmation["cart"]["total"]

    if total > 2000 and not confirm_high_value:
        return {
            "success": False,
            "message": "Explicit confirmation required for orders above ₹2000"
        }

    order_id = "ORD-" + secrets.token_hex(4).upper()

    order = {
        "order_id": order_id,
        "user_id": user_id,
        "restaurant_id": confirmation["restaurant_id"],
        "items": confirmation["cart"]["items"],
        "total": total,
        "status": "confirmed",
        "created_at": datetime.now(timezone.utc).isoformat(),
        "status_history": ["confirmed"]
    }

    orders[order_id] = order

    user_carts[user_id] = {}

    del pending_confirmations[confirmation_id]

    return {
        "success": True,
        "message": "Order placed successfully",
        "order": order
    }


def advance_order_status(user_id, order_id):
    order = orders.get(order_id)

    if order is None or order["user_id"] != user_id:
        return {
            "success": False,
            "message": "Order not found"
        }

    current_status = order["status"]

    if current_status in ["delivered", "cancelled"]:
        return {
            "success": False,
            "message": "Order has already reached its final status",
            "status": current_status
        }

    current_index = ORDER_STATUSES.index(current_status)
    next_status = ORDER_STATUSES[current_index + 1]

    order["status"] = next_status
    order["status_history"].append(next_status)

    return {
        "success": True,
        "message": "Order status updated",
        "order": order
    }


def track_order(user_id, order_id):
    order = orders.get(order_id)

    if order is None or order["user_id"] != user_id:
        return {
            "success": False,
            "message": "Order not found"
        }

    return {
        "success": True,
        "order": order
    }


def cancel_order(user_id, order_id):
    order = orders.get(order_id)

    if order is None or order["user_id"] != user_id:
        return {
            "success": False,
            "message": "Order not found"
        }

    if order["status"] not in ["confirmed", "preparing"]:
        return {
            "success": False,
            "message": "Order cannot be cancelled at this stage"
        }

    order["status"] = "cancelled"
    order["status_history"].append("cancelled")

    return {
        "success": True,
        "message": "Order cancelled successfully",
        "order": order
    }
