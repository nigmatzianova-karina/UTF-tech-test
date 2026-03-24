from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('foods', views.get_food, name='get_foods'),
]