from django.urls import path
from . import views

urlpatterns = [
    path('', views.page_accueil, name='page_accueil'), 
    path('voitures/', views.liste_voitures, name='liste_voitures'), 
    path('reservation/', views.creer_reservation, name='creer_reservation'),
    path('confirmation/', views.page_confirmation, name='page_confirmation'),
]



    
    