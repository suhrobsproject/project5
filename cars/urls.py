from django.contrib import admin
from django.urls import path
from .model import malibu, equinox, tracker, kia_k5, hyundai_tucson

urlpatterns = [
    path('admin/', admin.site.urls),
    path('malibu', malibu),
    path('equinox', equinox),
    path('tracker', tracker),
    path('kia_k5', kia_k5),
    path('hyundai_tucson', hyundai_tucson)
]