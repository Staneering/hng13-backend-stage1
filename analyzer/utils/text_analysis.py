import hashlib
from collections import Counter


def normalize_text(value: str) -> str:
    """
    Normalize text for case-insensitive or uniform comparisons.
    - Converts to lowercase.
    - Strips leading/trailing whitespace.
    """
    if not isinstance(value, str):
        raise TypeError("Value must be a string.")
    return value.strip().lower()


def compute_length(value: str) -> int:
    """
    Return the total number of characters in the string.
    """
    if not isinstance(value, str):
        raise TypeError("Value must be a string.")
    return len(value)


def is_palindrome(value: str) -> bool:
    """
    Check if a string is a palindrome.
    - Case-insensitive
    - Ignores all whitespace
    Example:
        "Race car" → True
        "Hello" → False
    """
    if not isinstance(value, str):
        raise TypeError("Value must be a string.")
    normalized = ''.join(value.lower().split())  # remove whitespace
    return normalized == normalized[::-1]


def unique_characters(value: str) -> int:
    """
    Return the count of unique characters in the string.
    (Whitespace counts as a character.)
    """
    if not isinstance(value, str):
        raise TypeError("Value must be a string.")
    return len(set(value))


def word_count(value: str) -> int:
    """
    Count the number of words in the string.
    Words are split by whitespace.
    """
    if not isinstance(value, str):
        raise TypeError("Value must be a string.")
    return len(value.split())


def generate_sha256(value: str) -> str:
    """
    Generate a deterministic SHA-256 hash of the string.
    Returns the hexadecimal digest.
    """
    if not isinstance(value, str):
        raise TypeError("Value must be a string.")
    return hashlib.sha256(value.encode('utf-8')).hexdigest()


def character_frequency_map(value: str, include_whitespace: bool = False) -> dict:
    """
    Count how many times each character appears in the string.
    If include_whitespace=False, all whitespace is ignored.
    Returns a dictionary mapping {character: frequency}.
    """
    if not isinstance(value, str):
        raise TypeError("Value must be a string.")

    text = value if include_whitespace else value.replace(" ", "")
    return dict(Counter(text))
