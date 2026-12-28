"""Rule 4 - truncate (synthetic filler module)."""


THRESHOLD = 4


def apply(value):
    """Apply rule 4 to a string value."""
    return value[: THRESHOLD * 10]


def describe():
    return "rule 4: truncate"
