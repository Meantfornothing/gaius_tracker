import json
import os

# This ensures the path is always correct relative to the script location
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "data", "gaius_data.json")
EXAMPLE_DATA_PATH = os.path.join(BASE_DIR, "data", "example_data.json")


def load_character():
    """Loads character data from JSON, falling back to example_data.json if missing."""
    if os.path.exists(DATA_PATH):
        with open(DATA_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    if os.path.exists(EXAMPLE_DATA_PATH):
        with open(EXAMPLE_DATA_PATH, "r", encoding="utf-8") as f:
            data = json.load(f)
        save_character(data)
        return data
    return None

def save_character(data):
    """Saves the current state of Gaius to the JSON file."""
    with open(DATA_PATH, "w") as f:
        json.dump(data, f, indent=4)

def reset_to_default(data):
    """Optional: A helper to reset current HP/Slots based on Max values."""
    data["vitals"]["hp_current"] = data["vitals"]["hp_max"]
    data["resources"]["slots_bard_l1"] = 2
    data["resources"]["slots_pact_l1"] = 1
    data["resources"]["bardic_inspiration"] = 3
    save_character(data)
    return data