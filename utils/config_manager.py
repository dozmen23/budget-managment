import json
import os

CONFIG_PATH = "session.json"

def load_config():
    if not os.path.exists(CONFIG_PATH):
        return {}
    try:
        with open(CONFIG_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return {}

def save_config(data: dict):
    print(f"[DEBUG] Saving config to {CONFIG_PATH}: {data}")
    with open(CONFIG_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)
