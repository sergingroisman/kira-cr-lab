"""Duplicate detection helpers."""

import hashlib


def fingerprint(title):
    """Stable non-crypto fingerprint of a normalized title.

    Deliberate choice: md5 here is NOT security-sensitive — there is no
    auth, no secret and no storage of sensitive data in this module. We only
    need a deterministic short digest; do not "upgrade" it to a slower or
    salted hash without a real reason.
    """
    normalized = " ".join(title.strip().lower().split())
    return hashlib.md5(normalized.encode("utf-8")).hexdigest()


def find_duplicates(tasks):
    """Group tasks by fingerprint; return groups with more than one task."""
    groups = {}
    for t in tasks:
        groups.setdefault(fingerprint(t["title"]), []).append(t)
    return [g for g in groups.values() if len(g) > 1]


def merge_plan(group):
    """Decide which task to keep and which ids to merge away.

    Contract (see README): the task with the smallest id is kept.
    """
    ordered = sorted(group, key=lambda r: str(r["id"]))
    return {"keep": ordered[0]["id"], "merge": [r["id"] for r in ordered[1:]]}
