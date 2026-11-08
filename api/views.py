"""Представления приложения api."""

from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import viewsets

from newfilms.models import Movie

from .filters import MovieFilter
from .serializers import MovieSerializer


class MovieViewSet(viewsets.ReadOnlyModelViewSet):
    """API фильмов только для чтения."""

    queryset = Movie.objects.all()
    serializer_class = MovieSerializer
    filter_backends = (DjangoFilterBackend,)
    filterset_class = MovieFilter
