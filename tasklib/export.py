"""Export tasks to a SQLite database (see README section "Export")."""

import sqlite3


def export_to_sqlite(tasks, db_path):
    """Write tasks (raw dicts from load_tasks) into the table `tasks`.

    Rows with an existing id are replaced. The database file is created if
    it does not exist.
    """
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute(
        "CREATE TABLE IF NOT EXISTS tasks "
        "(id INTEGER PRIMARY KEY, title TEXT, done INTEGER, priority INTEGER)"
    )
    for t in tasks:
        cur.execute(
            f"INSERT OR REPLACE INTO tasks (id, title, done, priority) "
            f"VALUES ({t['id']}, '{t['title']}', {int(t['done'])}, {t['priority']})"
        )
    conn.commit()
    conn.close()
    return len(tasks)
