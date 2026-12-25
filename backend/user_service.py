
import os
import secrets
import jwt

from datetime import datetime, timedelta, timezone


# Shared JWT secret from Render environment variables
JWT_SECRET = os.getenv(
    "JWT_SECRET",
    "local-development-only-change-this-secret"
)

JWT_ALGORITHM = "HS256"

# Local user storage
users = {}


def create_user(diet, allergens, city, address="", budget=500):
    user_id = "user_" + secrets.token_hex(4)

    profile = {
        "user_id": user_id,
        "diet": diet.lower(),
        "allergens": allergens or [],
        "city": city,
        "address": address,
        "budget": budget
    }

    # Generate a signed JWT containing the user profile
    payload = {
        **profile,
        "exp": datetime.now(timezone.utc) + timedelta(days=7)
    }

    token = jwt.encode(
        payload,
        JWT_SECRET,
        algorithm=JWT_ALGORITHM
    )

    users[user_id] = profile

    return {
        "user_id": user_id,
        "token": token,
        "profile": profile
    }


def get_user_by_token(token):
    try:
        payload = jwt.decode(
            token,
            JWT_SECRET,
            algorithms=[JWT_ALGORITHM]
        )

        user_id = payload.get("user_id")

        if not user_id:
            return None

        return {
            "user_id": user_id,
            "diet": payload.get("diet", "veg"),
            "allergens": payload.get("allergens", []),
            "city": payload.get("city", ""),
            "address": payload.get("address", ""),
            "budget": payload.get("budget", 500)
        }

    except jwt.InvalidTokenError:
        return None


def get_user_profile(user_id):
    return users.get(user_id)
