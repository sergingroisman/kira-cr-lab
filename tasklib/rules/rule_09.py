"""Rule 9 - prefix check (synthetic filler module)."""


THRESHOLD = 9


def apply(value):
    """Apply rule 9 to a string value."""
    return value.startswith("rule-")


def describe():
    return "rule 9: prefix check"
