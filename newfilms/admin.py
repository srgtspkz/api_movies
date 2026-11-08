"""Админка приложения newfilms."""

from django.contrib import admin
from django.utils.html import format_html
from import_export.admin import ImportExportModelAdmin
from import_export.formats.base_formats import CSV

from utils.constants import EXPORT_FILENAME, PREVIEW_HEIGHT, PREVIEW_WIDTH

from .models import Movie
from .resources import MovieResource


class TitleFilter(admin.SimpleListFilter):
    """Фильтр по названию в порядке ID."""

    title = "Название"
    parameter_name = "title"

    def lookups(self, request, model_admin):
        """Возвращает варианты фильтра."""
        movies = Movie.objects.order_by("id")
        return [(movie.id, movie.title) for movie in movies]

    def queryset(self, request, queryset):
        """Фильтрует фильмы по выбранному варианту."""
        if self.value():
            return queryset.filter(id=self.value())
        return queryset


@admin.register(Movie)
class MovieAdmin(ImportExportModelAdmin):
    """Админка фильмов."""

    resource_classes = (MovieResource,)
    import_formats = (CSV,)
    export_formats = (CSV,)
    list_display = (
        "id",
        "title",
        "duration",
        "image_preview",
        "trailer_preview",
    )
    list_display_links = ("id",)
    list_filter = (TitleFilter,)
    search_fields = ("title",)
    search_help_text = "Поиск по названию фильма"
    readonly_fields = ("image_preview", "trailer_preview")

    @admin.display(description="Постер")
    def image_preview(self, obj):
        """Возвращает миниатюру изображения фильма."""
        if obj.image:
            return format_html(
                '<img src="{}" width="{}" height="{}" '
                'style="object-fit: cover; border-radius: 4px;">',
                obj.image.url,
                PREVIEW_WIDTH,
                PREVIEW_HEIGHT,
            )
        return "—"

    @admin.display(description="Трейлер")
    def trailer_preview(self, obj):
        """Возвращает ссылку на трейлер фильма."""
        if obj.trailer_link:
            return format_html(
                '<a href="{}" target="_blank" rel="noopener noreferrer">'
                "Смотреть</a>",
                obj.trailer_link,
            )
        return "—"

    def get_export_filename(self, request, queryset, file_format):
        """Возвращает имя файла экспорта без даты."""
        return f"{EXPORT_FILENAME}.{file_format.get_extension()}"
