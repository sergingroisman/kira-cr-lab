"""Rule 7 - title-case (synthetic filler module)."""


THRESHOLD = 7


def apply(value):
    """Apply rule 7 to a string value."""
    return value.title()


def describe():
    return "rule 7: title-case"
