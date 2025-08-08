from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CityIncidentViewSet, coverage

router = DefaultRouter()
router.register(r"incidents", CityIncidentViewSet)

urlpatterns = [
    path("", include(router.urls)),
    path("analytics/coverage/", coverage),
]
