
import requests

from django.conf import settings
from django.shortcuts import get_object_or_404

from rest_framework import viewsets
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.viewsets import ReadOnlyModelViewSet
from rest_framework.pagination import CursorPagination, LimitOffsetPagination
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework.permissions import AllowAny, IsAuthenticated, IsAdminUser

from .models import Venue
from .serializers import VenueSerializer
from .permissions import IsOwnerOrReadOnly


class CityListView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        cities = [
            {"name": "Ahmedabad", "state": "Gujarat", "venue_count": 15},
            {"name": "Mumbai", "state": "Maharashtra", "venue_count": 25},
            {"name": "Jaipur", "state": "Rajasthan", "venue_count": 10},
            {"name": "Delhi", "state": "Delhi", "venue_count": 30},
            {"name": "Pune", "state": "Maharashtra", "venue_count": 12},
            {"name": "Surat", "state": "Gujarat", "venue_count": 8}
        ]

        return Response(cities)


class VenueLimitOffsetPagination(LimitOffsetPagination):
    default_limit = 5
    max_limit = 20


class VenueViewSet(viewsets.ModelViewSet):
    queryset = Venue.objects.all().order_by('id')
    serializer_class = VenueSerializer
    pagination_class = VenueLimitOffsetPagination

    filter_backends = [SearchFilter, OrderingFilter]
    search_fields = ['name', 'city']
    ordering_fields = ['price_per_day', 'capacity', 'name']

    def get_permissions(self):
        if self.action == 'destroy':
            return [IsAdminUser()]

        return [IsAuthenticated(), IsOwnerOrReadOnly()]

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class VenueCursorPagination(CursorPagination):
    page_size = 4
    ordering = '-created_at'


class VenueFeedViewSet(ReadOnlyModelViewSet):
    queryset = Venue.objects.all().order_by('-created_at')
    serializer_class = VenueSerializer
    pagination_class = VenueCursorPagination


class VenueWeatherView(APIView):

    def get(self, request, venue_id):

        venue = get_object_or_404(Venue, id=venue_id)

        url = "https://api.openweathermap.org/data/2.5/weather"

        params = {
            "q": venue.city,
            "appid": settings.OPENWEATHER_API_KEY,
            "units": "metric"
        }

        response = requests.get(url, params=params)

        print(response.status_code)
        print(response.json())

        if response.status_code != 200:
            return Response({
                "detail": "Weather API error",
                "message": response.json()
            }, status=response.status_code)

        data = response.json()

        temp = data["main"]["temp"]
        condition = data["weather"][0]["main"]

        outdoor_ok = True

        if venue.is_outdoor and condition in [
            "Rain",
            "Drizzle",
            "Thunderstorm"
        ]:
            outdoor_ok = False

        return Response({
            "venue": venue.name,
            "city": venue.city,
            "temp_c": temp,
            "condition": condition,
            "outdoor_ok": outdoor_ok
        })
