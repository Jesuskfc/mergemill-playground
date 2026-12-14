"""Tiny text utilities."""
import re


def word_count(text: str) -> int:
    """Return the number of words in ``text``."""
    return len(text.split(" "))


def camel_to_snake(name: str) -> str:
    """Convert a camelCase or PascalCase identifier to snake_case.

    Only ASCII letters (A-Z, a-z) and digits are considered when splitting words.
    """
    s = re.sub(r"([A-Z]+)([A-Z][a-z])", r"\1_\2", name)
    s = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", s)
    return s.lower()
