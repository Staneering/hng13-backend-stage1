from django.db import IntegrityError
from analyzer.models import AnalyzedString
from analyzer.utils import text_analysis as ta

import logging
logger = logging.getLogger(__name__)

class DuplicateStringError(Exception):
    """Raised when a string with the same SHA-256 hash already exists in the DB."""
    pass


def analyze_and_store_string(value: str) -> AnalyzedString:
    """
    Analyze a string, compute its properties, and store the result in the database.

    Steps:
    1. Validate input.
    2. Compute sha256 hash.
    3. Check for duplicates.
    4. Compute analysis properties using text_analysis helpers.
    5. Persist to DB.
    6. Return the saved model instance.

    Raises:
        DuplicateStringError: if a record with the same hash already exists.
        TypeError: if value is not a string.
        ValueError: if value is empty.
    """

    # Step 1: Validate input
    if not isinstance(value, str):
        raise TypeError("Input must be a string.")
    if not value.strip():
        raise ValueError("Input string cannot be empty.")

    # Step 2: Compute SHA-256 hash
    sha256_hash = ta.generate_sha256(value)

    # Step 3: Check for existing record (duplicate)
    existing = AnalyzedString.objects.filter(sha256_hash=sha256_hash).first()
    if existing:
        raise DuplicateStringError("This string has already been analyzed.")

    # Step 4: Compute properties using helpers
    properties = {
        "length": ta.compute_length(value),
        "is_palindrome": ta.is_palindrome(value),
        "unique_characters": ta.unique_characters(value),
        "word_count": ta.word_count(value),
        "character_frequency_map": ta.character_frequency_map(value),
        "sha256_hash": sha256_hash
    }

    # Step 5: Persist to DB
    try:
        analyzed = AnalyzedString.objects.create(
            value=value,
            sha256_hash=sha256_hash,
            properties=properties
        )
    except IntegrityError:
        raise DuplicateStringError("Duplicate entry detected at database level.")

    # Step 6: Return the saved model instance
    return analyzed
