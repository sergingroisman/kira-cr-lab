"""Rendering helpers."""


def render_list(tasks):
    """Render tasks as text; each line ends with how many tasks share
    the same priority."""
    lines = []
    for t in tasks:
        count = 0
        for u in tasks:
            if u["priority"] == t["priority"]:
                count += 1
        lines.append("{} [x{}]".format(t["title"], count))
    return "\n".join(lines)


def proc(tasks, f=0):
    # f: 0 = keep order, 1 = done items first
    if f == 1:
        return sorted(tasks, key=lambda r: (not r["done"], r["id"]))
    return tasks
