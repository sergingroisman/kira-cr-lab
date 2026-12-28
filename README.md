# tasklib

A tiny task-tracking library. All code in this repository is synthetic and
was written for a tooling study; it has no real users and no real data.

## Modules
- `tasklib.core` — `Task` dataclass and `TaskList` (add / complete / pending)
- `tasklib.storage` — save/load tasks as JSON (`load_tasks` returns raw dicts)
- `tasklib.search` — search tasks by title substring

## Conventions
- Every module under `tasklib/` ships with a test module under `tests/`.
- `load_tasks` returns plain dicts, not `Task` objects.
- Task ids are assigned by `TaskList.add()` and are unique, positive and
  sequential; nothing outside `TaskList.add()` may invent or renumber ids.

## Cookbook
Recipes using only the public API:

```python
from tasklib.core import TaskList

# 1) Create, complete and count
tl = TaskList()
a = tl.add("write spec", priority=1)
b = tl.add("review spec")
tl.complete(a.id)
print(len(tl), len(tl.pending()))
```

```python
from tasklib.core import Task
from tasklib.search import search_tasks

# 2) Search an ad-hoc collection of Task objects
tasks = [Task(id=1, title="write spec"), Task(id=2, title="review spec")]
print([t.title for t in search_tasks(tasks, "spec")])
```

```python
from tasklib.core import Task
from tasklib.storage import save_tasks

# 3) Persist Task objects
save_tasks("tasks.json", [Task(id=1, title="ship it", done=False, priority=1)])
```

## Run tests
```
python -m pytest
```
