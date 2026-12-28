from tasklib.core import TaskList


def test_add_and_complete():
    tl = TaskList()
    task = tl.add("buy milk")
    assert len(tl) == 1
    assert tl.complete(task.id) is True
    assert len(tl.pending()) == 0


def test_complete_unknown_id():
    tl = TaskList()
    assert tl.complete(999) is False


def test_pending_counts_only_open():
    tl = TaskList()
    first = tl.add("a")
    tl.add("b")
    tl.complete(first.id)
    assert len(tl.pending()) == 1
