from django.urls import path
from . import views

urlpatterns = [
    path('mis-reservas/', views.mis_reservas, name='mis_reservas'),
    path('cancelar/<int:pk>/', views.cancelar, name='cancelar'),
]