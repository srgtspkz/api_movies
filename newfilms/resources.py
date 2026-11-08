"""Ресурсы импорта и экспорта приложения newfilms."""

from import_export import fields, resources

from .models import Movie


class MovieResource(resources.ModelResource):
    """Ресурс импорта и экспорта фильмов."""

    title = fields.Field(
        attribute="title",
        column_name="Название",
    )
    duration = fields.Field(
        attribute="duration",
        column_name="Длительность (мин)",
    )
    image = fields.Field(
        attribute="image",
        column_name="Изображение",
    )
    trailer_link = fields.Field(
        attribute="trailer_link",
        column_name="Ссылка на трейлер",
    )

    class Meta:
        """Метаданные ресурса."""

        model = Movie
        fields = (
            "id",
            "title",
            "duration",
            "image",
            "trailer_link",
        )
        export_order = fields
        skip_unchanged = True
        report_skipped = True
