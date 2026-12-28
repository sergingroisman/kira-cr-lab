"""CSV import for task lists."""

import csv

from .core import Task


def import_csv(path, tasklist):
    """Import tasks from a CSV file with columns id,title,done,priority.

    Rows are appended to the given TaskList in file order.
    """
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    imported = []
    for i, row in enumerate(rows):
        task = Task(
            id=i,
            title=row["title"],
            done=row["done"].strip().lower() in ("1", "true", "yes"),
            priority=int(row.get("priority") or 2),
        )
        tasklist._tasks.append(task)
        imported.append(task)
    return imported
