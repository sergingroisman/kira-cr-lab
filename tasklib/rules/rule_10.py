"""Rule 10 - underscore to dash (synthetic filler module)."""


THRESHOLD = 10


def apply(value):
    """Apply rule 10 to a string value."""
    return value.replace("_", "-")


def describe():
    return "rule 10: underscore to dash"
