from django.urls import path
from . import views

urlpatterns = [
    path('agregar/', views.agregar_auto, name='agregar_auto'),
    path('lista/', views.lista_autos, name='lista_autos'),
]