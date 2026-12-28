"""Search tasks by title substring."""

from .cache import EMPTY_SENTINEL, SearchResultCache

_cache = SearchResultCache()


def search_tasks(tasks, query, case_sensitive=False):
    hit = _cache.get(query)
    if hit is not EMPTY_SENTINEL:
        return hit
    if case_sensitive:
        rows = [t for t in tasks if query in t.title]
    else:
        q = query.lower()
        rows = [t for t in tasks if q in t.title.lower()]
    _cache.put(query, rows)
    return rows
