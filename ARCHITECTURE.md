
# Twiggy Genie - System Architecture

## 1. Overview

Twiggy Genie is a food ordering platform built with FastAPI, Python, JavaScript, and Model Context Protocol (MCP).

The system allows users to search restaurants, browse menus, add dishes to carts, preview orders, place orders, track orders, and cancel orders.

## 2. High-Level Architecture

```text
             USER
               |
               v
       GENIE WEB INTERFACE
          HTML / CSS / JS
               |
          FastAPI REST API
               |
       ---------------------
       |         |         |
       v         v         v
    User      Restaurant  Menu
   Service     Service   Service
       |         |         |
       ---------------------
               |
               v
          Cart Service
               |
          Safety Service
               |
               v
          Order Service
               |
               v
          JSON DATASET
               
       REMOTE MCP SERVER
               |
       Streamable HTTP
               |
       MCP Client / AI Assistant
```

## 3. Technology Stack

| Component | Technology |
|---|---|
| Backend | Python, FastAPI |
| Frontend | HTML, CSS, JavaScript |
| AI Integration | Model Context Protocol |
| MCP Transport | Streamable HTTP |
| Data Storage | JSON datasets |
| API Testing | FastAPI Swagger UI |

## 4. Backend Modules

### User Service
- Creates user profiles.
- Generates bearer authentication tokens.
- Stores dietary preferences and allergens.

### Restaurant Service
- Searches restaurants by city.
- Supports cuisine-based filtering.

### Menu Service
- Retrieves restaurant menus.
- Searches dishes by restaurant, type, and price.

### Safety Service
- Validates dietary preferences.
- Checks dish allergens.
- Rejects unsafe food items.

### Cart Service
- Maintains separate carts for users.
- Adds and removes dishes.
- Calculates cart totals.

### Order Service
- Generates order previews.
- Creates confirmation IDs.
- Places confirmed orders.
- Tracks order status.
- Supports order cancellation.

## 5. MCP Architecture

The MCP server exposes tools through Streamable HTTP.

Available tools:

1. create_test_user
2. search_restaurants
3. get_menu
4. add_to_cart
5. view_cart
6. preview_order
7. place_order
8. track_order
9. cancel_order

MCP endpoint:

`http://127.0.0.1:8001/mcp`

## 6. Order Lifecycle

```text
Restaurant Search
       |
       v
   View Menu
       |
       v
   Add to Cart
       |
       v
  Preview Order
       |
       v
 User Confirmation
       |
       v
   Place Order
       |
       v
  Track Order
       |
       v
 Cancel or Complete
```

## 7. Safety Architecture

Before adding a dish, the system checks:

- User dietary preference.
- Dish vegetarian classification.
- Jain-friendly classification when applicable.
- User allergen restrictions.

Unsafe dishes are rejected before entering the cart.

Order placement requires a valid preview confirmation ID.

## 8. Dataset

The project uses the supplied JSON datasets:

- 120 restaurants.
- 3,000 dishes.
- 40 sample user intents.
- Six supported Indian cities.

Original dataset IDs are preserved.

## 9. Evaluation

An initial evaluation was performed on 25 sample intents.

- 17 passed.
- 0 failed.
- 8 not tested.
- Reported pass rate: 68%.
- Average latency: 7.1295 seconds.

The current evaluation focuses on backend dietary and allergen safety checks. Other natural-language and order-management expectations require separate evaluation.

## 10. Future Improvements

- Full natural-language intent understanding.
- Improved ETA calculation using restaurant and delivery locations.
- Complete high-value order confirmation handling.
- Persistent database storage.
- More comprehensive automated evaluation.
