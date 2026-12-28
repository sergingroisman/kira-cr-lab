from tasklib.history import SearchHistory, MISSING


def test_record_and_recall():
    history = SearchHistory()
    history.record("spec", ["a", "b"])
    assert history.recall("spec") == ["a", "b"]
    assert history.recall("nope") is MISSING


def test_recall_missing_returns_marker():
    history = SearchHistory()
    assert history.recall("anything") is MISSING
