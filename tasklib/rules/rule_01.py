"""Rule 1 - normalize spacing (synthetic filler module)."""


THRESHOLD = 1


def apply(value):
    """Apply rule 1 to a string value."""
    return value.strip().lower()


def describe():
    return "rule 1: normalize spacing"
