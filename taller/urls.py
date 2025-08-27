from django.urls import path
from . import views

urlpatterns = [
    path('mecanicos/', views.mecanicos_list, name='mecanicos_list'),
    path('vehiculos/', views.vehiculos_list, name='vehiculos_list'),
    path('procedimientos/', views.procedimientos_list, name='procedimientos_list'),
]
