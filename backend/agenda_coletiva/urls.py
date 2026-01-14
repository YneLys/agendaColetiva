"""
URL configuration for agenda_coletiva project.
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/', include('apps.accounts.urls')),
    path('api/groups/', include('apps.groups.urls')),
    path('api/events/', include('apps.events.urls')),
    path('api/availability/', include('apps.availability.urls')),
    path('api/holidays/', include('apps.holidays.urls')),
]
