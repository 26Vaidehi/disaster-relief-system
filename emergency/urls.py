from django.urls import path
from . import views

urlpatterns = [
    path('request-help/', views.request_help_view, name='request_help'),
    path('available/', views.available_requests_view, name='available_requests'),
    path('accept/<int:request_id>/', views.accept_request_view, name='accept_request'),
    path('my-rescues/', views.my_rescues_view, name='my_rescues'),
    path('resolve/<int:request_id>/', views.update_status_view, name='update_status'),
    path('my-requests/', views.my_requests_view, name='my_requests'),
path('track/<int:request_id>/', views.track_volunteer_view, name='track_volunteer'),
path('update-location/<int:request_id>/', views.update_location_view, name='update_location'),
path('get-location/<int:request_id>/', views.get_location_view, name='get_location'),
]