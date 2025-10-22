from rest_framework import serializers
from analyzer.models import AnalyzedString


class StringAnalyzeRequestSerializer(serializers.Serializer):
    """
    Serializer for validating POST input payloads to /api/strings/.
    Expected format:
        {
            "value": "some string to analyze"
        }
    """
    value = serializers.CharField(required=True, allow_blank=False)

    def validate_value(self, value):
        # Ensure the provided value is a string
        if not isinstance(value, str):
            raise serializers.ValidationError("`value` must be a string.")
        if not value.strip():
            raise serializers.ValidationError("`value` cannot be empty or whitespace only.")
        return value


class AnalyzedStringReadSerializer(serializers.ModelSerializer):
    """
    Read serializer for output formatting per spec:
    id (→ sha256_hash), value, properties, created_at (ISO 8601)
    """
    id = serializers.CharField(source="sha256_hash", read_only=True)

    class Meta:
        model = AnalyzedString
        fields = ["id", "value", "properties", "created_at"]
        read_only_fields = ["id", "value", "properties", "created_at"]
