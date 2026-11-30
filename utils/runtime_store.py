"""JSON file used to hand data (name, id) between features / parallel processes."""
import json
import os

from utils.config_reader import Config


def save(**values):
    path = Config.path("runtime_store")
    data = load() if os.path.exists(path) else {}
    data.update(values)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def load():
    with open(Config.path("runtime_store"), encoding="utf-8") as f:
        return json.load(f)


def clear():
    if os.path.exists(Config.path("runtime_store")):
        os.remove(Config.path("runtime_store"))
