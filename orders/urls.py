from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('ramazan/', views.ramazan_anasayfa, name='ramazan_rehberi'),
]