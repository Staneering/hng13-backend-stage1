from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from urllib.parse import unquote
from .serializers import StringInputSerializer, StringReadSerializer
from .models import StringRecord
from .services import string_service, nlp_parser

import logging
logger = logging.getLogger(__name__)
from rest_framework.response import Response

def error_response(message, code, status_code):
    """Unified error response format"""
    return Response(
        {"message": message, "code": code},
        status=status_code
    )

class StringCreateView(APIView):
    def post(self, request):
        serializer = StringInputSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_422_UNPROCESSABLE_ENTITY)
        
        value = serializer.validated_data['value']
        
        # Check for duplicates
        if StringRecord.objects.filter(value=value).exists():
            return Response(
                {"detail": "This string has already been analyzed."},
                status=status.HTTP_409_CONFLICT
            )
        
        analyzed = string_service.analyze_and_save(value)
        read_serializer = StringReadSerializer(analyzed)
        return Response(read_serializer.data, status=status.HTTP_201_CREATED)


class StringDetailView(APIView):
    def get(self, request, string_value):
        decoded_value = unquote(string_value)
        record = StringRecord.objects.filter(value=decoded_value).first()
        
        if not record:
            return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)
        
        serializer = StringReadSerializer(record)
        return Response(serializer.data)
    
    def delete(self, request, string_value):
        decoded_value = unquote(string_value)
        record = StringRecord.objects.filter(value=decoded_value).first()
        
        if not record:
            return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)
        
        record.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class StringListView(APIView):
    def get(self, request):
        filters = {}
        qs = StringRecord.objects.all()
        
        # Parse query parameters
        is_palindrome = request.query_params.get('is_palindrome')
        min_length = request.query_params.get('min_length')
        max_length = request.query_params.get('max_length')
        word_count = request.query_params.get('word_count')
        contains_char = request.query_params.get('contains_character')
        
        if is_palindrome is not None:
            filters['is_palindrome'] = is_palindrome.lower() == 'true'
            qs = qs.filter(properties__is_palindrome=filters['is_palindrome'])
        
        if min_length:
            filters['min_length'] = int(min_length)
            qs = qs.filter(properties__length__gte=filters['min_length'])
        
        if max_length:
            filters['max_length'] = int(max_length)
            qs = qs.filter(properties__length__lte=filters['max_length'])
        
        if word_count:
            filters['word_count'] = int(word_count)
            qs = qs.filter(properties__word_count=filters['word_count'])
        
        if contains_char:
            filters['contains_character'] = contains_char
            qs = qs.filter(value__icontains=contains_char)
        
        serializer = StringReadSerializer(qs, many=True)
        return Response({
            "results": serializer.data,
            "count": qs.count(),
            "filters_applied": filters
        })



class NaturalLanguageFilterView(APIView):
    def get(self, request):
        query = request.query_params.get('string')
        if not query:
            return Response({"detail": "Missing 'string' query parameter."}, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            parsed_filters = nlp_parser.parse(query)
        except ValueError as e:
            return Response({"detail": str(e)}, status=status.HTTP_400_BAD_REQUEST)
        
        qs = StringRecord.objects.all()
        
        if 'is_palindrome' in parsed_filters:
            qs = qs.filter(properties__is_palindrome=parsed_filters['is_palindrome'])
        
        if 'min_length' in parsed_filters:
            qs = qs.filter(properties__length__gte=parsed_filters['min_length'])
        
        if 'max_length' in parsed_filters:
            qs = qs.filter(properties__length__lte=parsed_filters['max_length'])
        
        serializer = StringReadSerializer(qs, many=True)
        
        return Response({
            "results": serializer.data,
            "count": qs.count(),
            "interpreted_query": parsed_filters
        })
