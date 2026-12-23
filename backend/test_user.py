from user_service import create_user, get_user_by_token

result = create_user(
    diet="veg",
    allergens=["peanuts"],
    city="Chennai",
    address="Anna Nagar",
    budget=500
)

print("User Created Successfully!")
print("User ID:", result["user_id"])
print("Token:", result["token"])

print("\nChecking user using token...")

profile = get_user_by_token(result["token"])

print("User Profile:", profile)