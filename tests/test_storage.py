from tasklib.core import Task
from tasklib.storage import save_tasks, load_tasks


def test_save_and_load_roundtrip(tmp_path):
    tasks = [Task(id=1, title="x", done=False, priority=3)]
    path = tmp_path / "tasks.json"
    save_tasks(path, tasks)
    assert load_tasks(path) == [
        {"id": 1, "title": "x", "done": False, "priority": 3}
    ]
