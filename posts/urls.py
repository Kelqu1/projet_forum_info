from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('contact/', views.contact, name='contact'),
    path('creation/', views.creation, name='creation'),
    path('decoration/', views.decoration, name='decoration'),
    path('login/', views.user_login, name='login'),
    path('modification/', views.modification, name='modification'),
    path('profil/', views.profil, name='profil'),
]