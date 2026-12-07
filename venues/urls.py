
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CityListView, VenueViewSet, VenueFeedViewSet
from .views import VenueWeatherView

router = DefaultRouter()

router.register('venues', VenueViewSet, basename='venue')
router.register('venue-feed', VenueFeedViewSet, basename='venue-feed')

urlpatterns = [
    path('api/cities/', CityListView.as_view(), name='cities'),
    path('api/', include(router.urls)),
    path("api/venue-weather/<int:venue_id>/",VenueWeatherView.as_view(),name="venue-weather"),
]