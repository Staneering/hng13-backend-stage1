from django.db import models


class AnalyzedString(models.Model):
    value = models.TextField(help_text="The original string submitted for analysis.")
    sha256_hash = models.CharField(
        max_length=64,
        unique=True,
        db_index=True,
        help_text="SHA-256 hash of the string for uniqueness and lookup."
    )
    properties = models.JSONField(
        default=dict,
        help_text="Stores computed string properties: length, is_palindrome, word_count, etc."
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.value[:50]}..." if len(self.value) > 50 else self.value
