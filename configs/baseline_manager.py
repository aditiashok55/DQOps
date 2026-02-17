import json
import os

BASELINE_PATH = "configs/baseline.json"

def save_baseline(profile: dict):
    os.makedirs("configs", exist_ok=True)
    with open(BASELINE_PATH, "w") as f:
        json.dump(profile, f, indent=2)

def load_baseline():
    if not os.path.exists(BASELINE_PATH):
        return None

    with open(BASELINE_PATH, "r") as f:
        return json.load(f)
