from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('contact/', views.contact, name='contact'),
    path('creation/', views.creation, name='creation'),
    path('decoration/<uuid:user_id>/', views.decoration, name='decoration'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('modification/', views.modification, name='modification'),
    path('profil/<str:pseudo>/', views.profil, name='profil'),
    path('post/<uuid:post_id>/', views.post_display, name='post_display'),
    path('rgpd/', views.rgpd, name='rgpd'),
    path('mentions_legales/', views.mentions_legales, name='mentions_legales'),
    path('plan-du-site/', views.plan_du_site, name='plan_du_site'),
    path('actualite/', views.actualite, name='actualite'),
    path('inscription/', views.inscription, name='inscription'),
    path('post_create/', views.post_create, name='post_create'),
]