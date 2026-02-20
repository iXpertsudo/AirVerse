from django.contrib import admin
from django.urls import path,include
from AirNova import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('home/', views.index),
    path('aircraft/',views.aircraft),
]
