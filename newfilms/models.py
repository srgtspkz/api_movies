"""Модели приложения newfilms."""

from django.db import models

from utils.constants import IMAGE_UPLOAD_PATH, TITLE_MAX_LENGTH


class Movie(models.Model):
    """Фильм."""

    title = models.CharField(
        verbose_name="Название",
        max_length=TITLE_MAX_LENGTH,
    )
    duration = models.PositiveIntegerField(
        verbose_name="Длительность (мин)",
    )
    image = models.ImageField(
        verbose_name="Изображение",
        upload_to=IMAGE_UPLOAD_PATH,
        blank=True,
    )
    trailer_link = models.URLField(
        verbose_name="Ссылка на трейлер",
        blank=True,
    )

    class Meta:
        """Метаданные модели."""

        verbose_name = "фильм"
        verbose_name_plural = "фильмы"
        ordering = ["id"]

    def __str__(self):
        """Возвращает название фильма."""
        return str(self.title)
