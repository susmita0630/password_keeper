from django.urls import path
from . import views

urlpatterns = [
    path('',              views.index,           name='index'),
    path('add/',          views.add_password,    name='add_password'),
    path('delete/<int:pk>/', views.delete_password, name='delete_password'),
]