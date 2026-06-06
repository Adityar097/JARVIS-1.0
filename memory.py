import json
import os
from datetime import datetime

FILE = "memory.json"

def load_memory():
    if not os.path.exists(FILE):
        return {"user": {}, "chat": []}
    with open(FILE, "r") as f:
        return json.load(f)

def save_memory(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

def add_chat(user, bot):
    data = load_memory()
    data["chat"].append({
        "time": str(datetime.now()),
        "user": user,
        "bot": bot
    })
    data["chat"] = data["chat"][-50:]
    save_memory(data)

def set_user(key, value):
    data = load_memory()
    data["user"][key] = value
    save_memory(data)

def get_user(key):
    data = load_memory()
    return data["user"].get(key, None)