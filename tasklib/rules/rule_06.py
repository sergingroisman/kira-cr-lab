"""Rule 6 - strip commas (synthetic filler module)."""


THRESHOLD = 6


def apply(value):
    """Apply rule 6 to a string value."""
    return value.replace(",", "")


def describe():
    return "rule 6: strip commas"
