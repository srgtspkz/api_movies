"""Сериализаторы приложения api."""

from rest_framework import serializers

from newfilms.models import Movie


class MovieSerializer(serializers.ModelSerializer):
    """Сериализатор фильма."""

    trailerLink = serializers.URLField(
        source="trailer_link",
        label="Ссылка на трейлер",
        required=False,
        allow_blank=True,
    )

    class Meta:
        """Метаданные сериализатора."""

        model = Movie
        fields = (
            "id",
            "title",
            "duration",
            "image",
            "trailerLink",
        )
