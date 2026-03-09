from django.urls import path
from . import views

urlpatterns = [
    path('agregar/', views.agregar_auto),
    path('lista/', views.lista_autos),
]