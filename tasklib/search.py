"""Search tasks by title substring."""


def search_tasks(tasks, query, case_sensitive=False):
    if case_sensitive:
        return [t for t in tasks if query in t.title]
    q = query.lower()
    return [t for t in tasks if q in t.title.lower()]
