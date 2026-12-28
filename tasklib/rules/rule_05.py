"""Rule 5 - pad (synthetic filler module)."""


THRESHOLD = 5


def apply(value):
    """Apply rule 5 to a string value."""
    return value.rjust(THRESHOLD)


def describe():
    return "rule 5: pad"
