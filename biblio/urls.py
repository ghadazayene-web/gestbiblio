from django.urls import path
from . import views

urlpatterns = [
    path('', views.liste_livres, name='liste_livres'),
    path('livre/<int:pk>/', views.livredetail, name='livredetail'),
    path('ajouter/', views.ajouter_livre, name='ajouter_livre'),
    path('modifier/<int:pk>/', views.modifier_livre, name='modifier_livre'),
    path('supprimer/<int:pk>/', views.supprimer_livre, name='supprimer_livre'),
]