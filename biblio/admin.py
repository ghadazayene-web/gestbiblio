from django.contrib import admin
from .models import Livre

@admin.register(Livre)
class LivreAdmin(admin.ModelAdmin):
    # Colonnes affichées dans la liste
    list_display = ('titre', 'auteur', 'date_publication')
    # Filtres sur le côté droit
    list_filter = ('date_publication', 'auteur')
    # Barre de recherche
    search_fields = ('titre', 'auteur')
    # Tri par défaut (par titre)
    ordering = ('titre',)