
import asyncio
import json
from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client


def get_result(response):
    if response.is_error:
        raise Exception(str(response))

    for item in response.content:
        if hasattr(item, "text"):
            return json.loads(item.text)

    raise Exception("No result returned")


async def main():
    print("Connecting to Twiggy Genie...")

    async with streamable_http_client(
        "http://127.0.0.1:8001/mcp"
    ) as (read_stream, write_stream):

        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()
            print("\nMCP Connected!")

            print("\n1. Creating user...")
            response = await session.call_tool(
                "create_test_user",
                arguments={
                    "diet": "veg",
                    "allergens": ["peanuts"],
                    "city": "Chennai",
                    "address": "Anna Nagar",
                    "budget": 500
                }
            )

            user = get_result(response)
            user_id = user["user_id"]
            print("User created:", user_id)

            print("\n2. Adding dish...")
            response = await session.call_tool(
                "add_to_cart",
                arguments={
                    "user_id": user_id,
                    "dish_id": "D0004",
                    "diet": "veg",
                    "allergens": ["peanuts"],
                    "quantity": 1
                }
            )
            print(get_result(response))

            print("\n3. Previewing order...")
            response = await session.call_tool(
                "preview_order",
                arguments={"user_id": user_id}
            )

            preview = get_result(response)
            print(preview)

            if not preview.get("success"):
                print("Preview failed. Order not placed.")
                return

            confirmation_id = preview.get("confirmation_id")

            if not confirmation_id:
                print("Confirmation ID missing. Order not placed.")
                return

            print("\n4. Placing confirmed order...")
            response = await session.call_tool(
                "place_order",
                arguments={
                    "user_id": user_id,
                    "confirmation_id": confirmation_id
                }
            )
            print(get_result(response))

            print("\nEND-TO-END MCP TEST COMPLETED!")


if __name__ == "__main__":
    asyncio.run(main())
