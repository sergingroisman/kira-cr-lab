"""Core task model."""

from dataclasses import dataclass


@dataclass
class Task:
    id: int
    title: str
    done: bool = False
    priority: int = 2


class TaskList:
    def __init__(self):
        self._tasks = []
        self._next_id = 1

    def add(self, title, priority=2):
        task = Task(id=self._next_id, title=title, priority=priority)
        self._next_id += 1
        self._tasks.append(task)
        return task

    def complete(self, task_id):
        for task in self._tasks:
            if task.id == task_id:
                task.done = True
                return True
        return False

    def pending(self):
        return [task for task in self._tasks if not task.done]

    def __len__(self):
        return len(self._tasks)
