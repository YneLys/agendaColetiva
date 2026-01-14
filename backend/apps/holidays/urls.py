from django.urls import path
from . import views

urlpatterns = [
    path('', views.list_holidays, name='list_holidays'),
]
