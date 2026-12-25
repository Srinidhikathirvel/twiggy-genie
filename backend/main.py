
from fastapi import FastAPI, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from .user_service import create_user, get_user_by_token
from .restaurant_service import search_restaurants
from .menu_service import get_menu, search_dishes
from .cart_service import add_to_cart, view_cart, remove_from_cart
from .order_service import (
    preview_order,
    place_order,
    track_order,
    cancel_order,
    advance_order_status
)

app = FastAPI(
    title="Twiggy Genie API",
    description="AI-powered food ordering platform",
    version="1.0.0"
)

# Allow frontend to communicate with backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500",
        "https://twiggy-genie-frontend-gj7y.onrender.com"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


class UserRequest(BaseModel):
    diet: str
    allergens: list[str] = Field(default_factory=list)
    city: str
    address: str = ""
    budget: int = 500


class AddCartRequest(BaseModel):
    dish_id: str
    quantity: int = 1


class PlaceOrderRequest(BaseModel):
    confirmation_id: str
    confirm_high_value: bool = False


def authenticate_user(authorization):
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Bearer token required")

    token = authorization.split(" ", 1)[1]
    profile = get_user_by_token(token)

    if profile is None:
        raise HTTPException(status_code=401, detail="Invalid token")

    return profile


@app.get("/")
def home():
    return {"message": "Welcome to Twiggy Genie!", "status": "running"}


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/api/eval/token")
def create_eval_token(request: UserRequest):
    result = create_user(
        diet=request.diet,
        allergens=request.allergens,
        city=request.city,
        address=request.address,
        budget=request.budget
    )
    return {"token": result["token"]}


@app.get("/api/restaurants")
def restaurants(city: str, cuisine: str = None):
    return search_restaurants(city=city, cuisine=cuisine)


@app.get("/api/menu/{restaurant_id}")
def menu(restaurant_id: str):
    return get_menu(restaurant_id)


@app.get("/api/dishes/search")
def dishes(
    restaurant_id: str = None,
    veg_type: str = None,
    max_price: int = None
):
    return search_dishes(
        restaurant_id=restaurant_id,
        veg_type=veg_type,
        max_price=max_price
    )


@app.post("/api/cart/add")
def cart_add(
    request: AddCartRequest,
    authorization: str = Header(None)
):
    profile = authenticate_user(authorization)

    return add_to_cart(
        user_id=profile["user_id"],
        dish_id=request.dish_id,
        diet=profile["diet"],
        allergens=profile["allergens"],
        quantity=request.quantity
    )


@app.get("/api/cart")
def cart_view(authorization: str = Header(None)):
    profile = authenticate_user(authorization)
    return view_cart(profile["user_id"])


@app.delete("/api/cart/{dish_id}")
def cart_remove(
    dish_id: str,
    authorization: str = Header(None)
):
    profile = authenticate_user(authorization)
    return remove_from_cart(profile["user_id"], dish_id)


@app.post("/api/order/preview")
def order_preview(authorization: str = Header(None)):
    profile = authenticate_user(authorization)
    return preview_order(profile["user_id"])


@app.post("/api/order/place")
def order_place(
    request: PlaceOrderRequest,
    authorization: str = Header(None)
):
    profile = authenticate_user(authorization)

    return place_order(
        user_id=profile["user_id"],
        confirmation_id=request.confirmation_id,
        confirm_high_value=request.confirm_high_value
    )


@app.get("/api/order/{order_id}")
def order_track(
    order_id: str,
    authorization: str = Header(None)
):
    profile = authenticate_user(authorization)
    return track_order(profile["user_id"], order_id)


@app.post("/api/order/{order_id}/cancel")
def order_cancel(
    order_id: str,
    authorization: str = Header(None)
):
    profile = authenticate_user(authorization)
    return cancel_order(profile["user_id"], order_id)


@app.post("/api/order/{order_id}/advance")
def order_advance(
    order_id: str,
    authorization: str = Header(None)
):
    profile = authenticate_user(authorization)
    return advance_order_status(profile["user_id"], order_id)
