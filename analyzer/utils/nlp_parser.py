import re

class NLPParseError(Exception):
    """Custom exception for invalid or ambiguous NLP queries."""
    pass


def parse(query: str):
    """
    Parse a natural-language filter query into structured filter dict.

    Supported patterns:
    - "palindrom" → {"is_palindrome": True}
    - "single word" / "one word" → {"word_count": 1}
    - "longer than N" / "longer than N characters" → {"min_length": N + 1}
    - "contains the letter x" / "strings containing the letter x" → {"contains_character": "x"}

    Returns:
        dict: {"filters": {...}, "interpreted_query": str}

    Raises:
        NLPParseError: when no valid pattern is detected or query is ambiguous.
    """

    if not query or not isinstance(query, str):
        raise NLPParseError("Query must be a non-empty string.")

    q = query.lower().strip()
    filters = {}

    # 1️⃣ Palindrome detection
    if "palindrom" in q:
        filters["is_palindrome"] = True

    # 2️⃣ Word count (single-word or one-word)
    if "single word" in q or "one word" in q:
        filters["word_count"] = 1

    # 3️⃣ "longer than N" pattern
    match = re.search(r"longer than (\d+)", q)
    if match:
        n = int(match.group(1))
        filters["min_length"] = n + 1

    # 4️⃣ "contains the letter x" or "strings containing the letter x"
    match = re.search(r"(?:contains|containing) (?:the letter )?([a-zA-Z])", q)
    if match:
        filters["contains_character"] = match.group(1).lower()

    # ✅ Validation: must have recognized at least one pattern
    if not filters:
        raise NLPParseError(f"Could not interpret query: '{query}'")

    # ✅ Return structured response
    return {
        "filters": filters,
        "interpreted_query": query
    }
