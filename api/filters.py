"""Фильтры приложения api."""

import django_filters

from newfilms.models import Movie
from utils.constants import SHORT_FILM_MAX_DURATION


class MovieFilter(django_filters.FilterSet):
    """Фильтр фильмов: поиск по названию и короткометражки."""

    search = django_filters.CharFilter(
        field_name="title",
        lookup_expr="icontains",
        label="Поиск по названию",
    )
    short = django_filters.ChoiceFilter(
        method="filter_short",
        label="Короткометражки",
        choices=(("false", "Нет"), ("true", "Да")),
        empty_label=None,
    )

    class Meta:
        """Метаданные фильтра."""

        model = Movie
        fields = ("search", "short")

    def filter_short(self, queryset, _name, value):
        """Оставляет фильмы длительностью до 40 минут включительно."""
        if value == "true":
            return queryset.filter(duration__lte=SHORT_FILM_MAX_DURATION)
        return queryset
