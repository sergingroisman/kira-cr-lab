"""Rule 2 - collapse whitespace (synthetic filler module)."""


THRESHOLD = 2


def apply(value):
    """Apply rule 2 to a string value."""
    return " ".join(value.split())


def describe():
    return "rule 2: collapse whitespace"
