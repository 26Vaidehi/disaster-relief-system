from django.urls import path
from . import views

urlpatterns = [
    path('add-shelter/', views.add_shelter_view, name='add_shelter'),
    path('add-supply/', views.add_supply_view, name='add_supply'),
    path('find-shelter/', views.find_shelter_view, name='find_shelter'),
]