from django.urls import path, include
from rest_framework import routers
from .views import (UserViewSet, CityListAPIView, CityDetailAPIView, PropertyListAPIView,
                    PropertyDetailAPIView, PropertyImageViewSet,
                    BookingListAPIView, BookingDetailAPIView, ReviewListAPIView,
                    ReviewDetailAPIView, AmenityListAPIView, AmenityDetailAPIView, RegisterView, CustomLoginView, LogoutView)

router = routers.SimpleRouter()
router.register(r'user', UserViewSet)
router.register(r'property_image', PropertyImageViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('property/', PropertyListAPIView.as_view(), name='property-list'),
    path('property/<int:pk>/', PropertyDetailAPIView.as_view(), name='property-detail'),
    path('booking/', BookingListAPIView.as_view(), name='booking-list'),
    path('booking/<int:pk>/', BookingDetailAPIView.as_view(), name='booking-detail'),
    path('review/', ReviewListAPIView.as_view(), name='review-list'),
    path('review/<int:pk>/', ReviewDetailAPIView.as_view(), name='review-detail'),
    path('amenity/', AmenityListAPIView.as_view(), name='amenity-list'),
    path('amenity/<int:pk>/', AmenityDetailAPIView.as_view(), name='amenity-detail'),
    path('city/', CityListAPIView.as_view(), name='city-list'),
    path('city/<int:pk>/', CityDetailAPIView.as_view(), name='city-detail'),
]
