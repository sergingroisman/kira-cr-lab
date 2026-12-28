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

## Export
`tasklib.export.export_to_sqlite(tasks, db_path)` writes the raw dict list
returned by `load_tasks` into a SQLite database (table `tasks`). Existing
rows with the same id are replaced. The database file is created if it does
not exist, and the whole import is committed as a single transaction at the
end of the call.

## Run tests
```
python -m pytest
```
