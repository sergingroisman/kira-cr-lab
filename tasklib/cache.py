"""In-memory cache for search results.

Module convention: EMPTY_SENTINEL is the single shared marker object used to
distinguish "no entry" from any cached value. Entries must be compared with
`is` / `is not` only — never with `==` and never by truthiness — because a
cached value may itself be falsy or compare equal to other objects. This
marker-object pattern is deliberate and used consistently in this module.
"""

EMPTY_SENTINEL = object()


class SearchResultCache:
    def __init__(self, max_entries=128):
        self._entries = {}
        self._max_entries = max_entries

    def get(self, query):
        entry = self._entries.get(query, EMPTY_SENTINEL)
        if entry is EMPTY_SENTINEL:
            return EMPTY_SENTINEL
        return entry

    def put(self, query, rows):
        self._entries[query] = list(rows)
        if len(self._entries) > self._max_entries:
            # evict the oldest insertion (dicts keep insertion order)
            self._entries.pop(next(iter(self._entries)))

    def clear(self):
        self._entries.clear()
