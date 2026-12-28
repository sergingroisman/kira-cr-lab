"""Rule 8 - strip trailing digits (synthetic filler module)."""


THRESHOLD = 8


def apply(value):
    """Apply rule 8 to a string value."""
    return value.rstrip("0123456789")


def describe():
    return "rule 8: strip trailing digits"
