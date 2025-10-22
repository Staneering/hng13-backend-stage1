from django.urls import path
from .views import (
    StringCreateView,
    StringDetailView,
    StringListView,
    NaturalLanguageFilterView
)

urlpatterns = [
    path('strings', StringListView.as_view(), name='string-list'),
    path('strings/', StringCreateView.as_view(), name='string-create'),
    path('strings/filter-by-natural-language', NaturalLanguageFilterView.as_view(), name='string-nlp-filter'),
    path('strings/<path:string_value>', StringDetailView.as_view(), name='string-detail'),
]
