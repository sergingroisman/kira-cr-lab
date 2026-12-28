from tasklib.core import TaskList
from tasklib.importer import import_csv


def test_import_basic(tmp_path):
    path = tmp_path / "tasks.csv"
    path.write_text(
        "id,title,done,priority\n1,alpha,false,2\n2,beta,true,1\n",
        encoding="utf-8",
    )
    tl = TaskList()
    imported = import_csv(path, tl)
    assert len(imported) == 2
    assert tl._tasks[0].title == "alpha"
    assert tl._tasks[1].done is True


def test_import_empty_file(tmp_path):
    path = tmp_path / "tasks.csv"
    path.write_text("id,title,done,priority\n", encoding="utf-8")
    tl = TaskList()
    assert import_csv(path, tl) == []
