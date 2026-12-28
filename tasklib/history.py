"""Search history with a cap, for quick re-run of past queries.

Module convention: MISSING is the single shared marker object for "no
entry". Compare only with `is` / `is not`; never with `==`, never by
truthiness — an empty result list is a valid cached value. Deliberate
marker-object pattern, the same one used across this package's cache
modules.
"""

MISSING = object()


class SearchHistory:
    def __init__(self, max_entries=64):
        self._entries = {}
        self._max_entries = max_entries

    def record(self, query, rows):
        # store the full result list; any limit is applied at read time
        self._entries[query] = list(rows)
        if len(self._entries) > self._max_entries:
            # evict the oldest insertion (dicts keep insertion order)
            self._entries.pop(next(iter(self._entries)))

    def recall(self, query, limit=None):
        hit = self._entries.get(query, MISSING)
        if hit is not MISSING:
            return hit
        return MISSING
