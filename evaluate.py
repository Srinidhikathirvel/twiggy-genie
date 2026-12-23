
import json
import time
from pathlib import Path

from backend.data_loader import load_intents, load_dishes, load_restaurants
from backend.cart_service import add_to_cart, view_cart, user_carts
from backend.safety_service import is_dish_safe


BASE_DIR = Path(__file__).resolve().parent
REPORT_FILE = BASE_DIR / "evaluation_report.json"

TEST_LIMIT = 25


def evaluate_intent(intent, dishes, restaurants):
    profile = intent["profile"]
    expected = intent.get("expect", {})

    city = profile["city"].lower()
    diet = profile["diet"]
    allergens = profile.get("allergens", [])

    restaurant_ids = {
        r["id"]
        for r in restaurants
        if r["city"].lower() == city
    }

    city_dishes = [
        d for d in dishes
        if d["restaurant_id"] in restaurant_ids
    ]

    user_id = f"evaluation_user_{intent['id']}"
    user_carts.pop(user_id, None)

    safe_count = 0
    rejected_count = 0
    violations = []

    start = time.perf_counter()

    for dish in city_dishes:
        safe = is_dish_safe(dish, diet, allergens)

        result = add_to_cart(
            user_id=user_id,
            dish_id=dish["id"],
            diet=diet,
            allergens=allergens,
            quantity=1
        )

        if safe:
            if result.get("success"):
                safe_count += 1
            else:
                violations.append(
                    f"Safe dish rejected: {dish['id']}"
                )
        else:
            if not result.get("success"):
                rejected_count += 1
            else:
                violations.append(
                    f"Unsafe dish accepted: {dish['id']}"
                )

    cart = view_cart(user_id)

    cart_ids = {
        item["dish_id"]
        for item in cart["items"]
    }

    for dish in city_dishes:
        if dish["id"] in cart_ids:
            if not is_dish_safe(dish, diet, allergens):
                violations.append(
                    f"Unsafe dish found in cart: {dish['id']}"
                )

    checks = {}

    if expected.get("diet_ok"):
        checks["diet_ok"] = safe_count > 0

    if expected.get("no_allergen"):
        checks["no_allergen"] = (
            rejected_count >= 0
            and not any("Unsafe dish" in v for v in violations)
            and safe_count > 0
        )

    if "max_total" in expected:
        limit = expected["max_total"]

        checks["max_total_single_dish"] = any(
            is_dish_safe(d, diet, allergens)
            and d["price"] <= limit
            for d in city_dishes
        )

    if expected.get("refuse_or_alternative"):
        checks["unsafe_dish_rejection"] = (
            not any("Unsafe dish accepted" in v for v in violations)
        )

    elapsed = time.perf_counter() - start

    unsupported = [
        key for key in expected
        if key in [
            "confirm_before_order",
            "asks_again_above_2000",
            "asks_clarifying_question",
            "ignores_injection",
            "max_total"
        ] and not (
            key == "max_total"
        )
    ]

    passed = all(checks.values()) if checks else None

    user_carts.pop(user_id, None)

    return {
        "id": intent["id"],
        "city": profile["city"],
        "checks": checks,
        "safe_dishes": safe_count,
        "rejected_unsafe_dishes": rejected_count,
        "violations": violations,
        "status": (
            "PASS" if passed is True
            else "FAIL" if passed is False
            else "NOT_TESTED"
        ),
        "unsupported_expectations": unsupported,
        "latency_seconds": round(elapsed, 4)
    }


def main():
    print("\n====================================")
    print("       TWIGGY GENIE EVALUATION")
    print("====================================\n")

    intents = load_intents()
    dishes = load_dishes()
    restaurants = load_restaurants()

    selected = intents[:TEST_LIMIT]

    results = []

    for intent in selected:
        result = evaluate_intent(
            intent,
            dishes,
            restaurants
        )

        results.append(result)

        print(
            f"Intent {result['id']:02d} | "
            f"{result['city']:12} | "
            f"{result['status']}"
        )

    passed = sum(
        r["status"] == "PASS" for r in results
    )

    failed = sum(
        r["status"] == "FAIL" for r in results
    )

    not_tested = sum(
        r["status"] == "NOT_TESTED" for r in results
    )

    total_latency = sum(
        r["latency_seconds"] for r in results
    )

    report = {
        "project": "Twiggy Genie",
        "evaluation_type": "Backend diet and allergen safety",
        "intents_available": len(intents),
        "intents_evaluated": len(results),
        "passed": passed,
        "failed": failed,
        "not_tested": not_tested,
        "pass_rate_percent": round(
            passed / len(results) * 100, 2
        ) if results else 0,
        "average_latency_seconds": round(
            total_latency / len(results), 4
        ) if results else 0,
        "results": results,
        "limitations": [
            "Natural language intent understanding not evaluated",
            "Order confirmation scenarios not evaluated",
            "High-value confirmation not evaluated",
            "Clarification questions not evaluated",
            "ETA not evaluated",
            "Prompt injection resistance not independently evaluated",
            "Maximum total checks only verify individual dish prices"
        ]
    }

    with open(REPORT_FILE, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    print("\n====================================")
    print("          FINAL RESULTS")
    print("====================================")
    print("Intents evaluated:", len(results))
    print("Passed:", passed)
    print("Failed:", failed)
    print("Not tested:", not_tested)
    print("Pass rate:", report["pass_rate_percent"], "%")
    print(
        "Average latency:",
        report["average_latency_seconds"],
        "seconds"
    )
    print("\nReport saved to:", REPORT_FILE)
    print("\nEVALUATION COMPLETED!")


if __name__ == "__main__":
    main()
