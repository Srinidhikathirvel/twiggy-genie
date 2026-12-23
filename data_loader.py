
import json
from pathlib import Path

# Project folder location
BASE_DIR = Path(__file__).resolve().parent.parent
DATASET_DIR = BASE_DIR / "dataset"


def load_json(filename):
    file_path = DATASET_DIR / filename

    if not file_path.exists():
        raise FileNotFoundError(
            f"Dataset file not found: {file_path}"
        )

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def load_restaurants():
    return load_json("restaurants.json")


def load_dishes():
    return load_json("dishes.json")


def load_intents():
    return load_json("intents.json")


if __name__ == "__main__":
    restaurants = load_restaurants()
    dishes = load_dishes()
    intents = load_intents()

    print("Dataset loaded successfully!")
    print("Restaurants:", len(restaurants))
    print("Dishes:", len(dishes))
    print("Intents:", len(intents))
