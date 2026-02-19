from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('iftar/', views.imsakiye_view, name='imsakiye'),
]