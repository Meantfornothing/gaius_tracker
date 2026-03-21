import json
import os

# This ensures the path is always correct relative to the script location
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "data", "gaius_data.json")


def load_character():
    """Loads character data from JSON. If file missing, returns None."""
    if os.path.exists(DATA_PATH):
        with open(DATA_PATH, "r") as f:
            return json.load(f)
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