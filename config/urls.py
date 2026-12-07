
from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter, SimpleRouter
from rest_framework.authtoken.views import obtain_auth_token
from django.http import HttpResponse

from venues.views import CityListView, VenueViewSet, VenueFeedViewSet


router = DefaultRouter()
router.register('venues', VenueViewSet, basename='venue')

feed_router = SimpleRouter()
feed_router.register('feed', VenueFeedViewSet, basename='venue-feed')



def home(request):
    return HttpResponse("Welcome to Django Project")

urlpatterns = [
    path('', home, name='home'),
    path('admin/', admin.site.urls),
    path('api/cities/', CityListView.as_view(), name='city_list'),
    path('api/', include(router.urls)),
    path('api/', include(feed_router.urls)),
    path('api-auth/', include('rest_framework.urls')),
    path('api/token/', obtain_auth_token, name='api_token_auth'),
    path("", include("venues.urls")),
]
