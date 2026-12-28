"""JSON storage. load_tasks returns raw dicts by convention."""

import json


def save_tasks(path, tasks):
    data = [
        {"id": t.id, "title": t.title, "done": t.done, "priority": t.priority}
        for t in tasks
    ]
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def load_tasks(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)
