import secrets

# Store user profiles and tokens
users = {}
tokens = {}


def create_user(diet, allergens, city, address="", budget=500):
    user_id = "user_" + secrets.token_hex(4)

    profile = {
        "user_id": user_id,
        "diet": diet.lower(),
        "allergens": allergens,
        "city": city,
        "address": address,
        "budget": budget
    }

    token = secrets.token_urlsafe(32)

    users[user_id] = profile
    tokens[token] = user_id

    return {
        "user_id": user_id,
        "token": token,
        "profile": profile
    }


def get_user_by_token(token):
    user_id = tokens.get(token)

    if user_id is None:
        return None

    return users.get(user_id)


def get_user_profile(user_id):
    return users.get(user_id)