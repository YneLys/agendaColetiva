from django.urls import path
from . import views

urlpatterns = [
    path('slots/', views.find_slots, name='find_slots'),
]
