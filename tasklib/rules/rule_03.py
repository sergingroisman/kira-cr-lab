"""Rule 3 - upper-case (synthetic filler module)."""


THRESHOLD = 3


def apply(value):
    """Apply rule 3 to a string value."""
    return value.upper()


def describe():
    return "rule 3: upper-case"
