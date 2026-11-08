"""Маршруты приложения api."""

from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import MovieViewSet

router = DefaultRouter()
router.register("newfilms", MovieViewSet, basename="newfilms")

urlpatterns = [path("", include(router.urls))]
