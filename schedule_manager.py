import json
import os

FILE = "schedules.json"


def load_schedules():
    if not os.path.exists(FILE):
        return {"schedules": []}

    with open(FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_schedules(data):
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)


def create_schedule(name, days, time):
    data = load_schedules()

    data["schedules"].append({
        "id": name,
        "days": days,
        "time": time
    })

    save_schedules(data)
    return True, name


def get_schedules():
    return load_schedules()["schedules"]