from django.shortcuts import render, redirect, get_object_or_404
from .models import Livre

# 1. Afficher la liste des livres
def liste_livres(request):
    query = request.GET.get('q')
    if query:
        livres = Livre.objects.filter(titre__icontains=query)
    else:
        livres = Livre.objects.all()
    # Utilisation stricte de ton fichier index.html
    return render(request, 'livres/index.html', {'livres': livres})

# 2. Afficher les détails d'un seul livre
def livredetail(request, pk):
    livre = get_object_or_404(Livre, pk=pk)
    # Utilisation stricte de ton fichier livredetail.html
    return render(request, 'livres/livredetail.html', {'livre': livre})

# 3. Ajouter un livre
def ajouter_livre(request):
    if request.method == "POST":
        Livre.objects.create(
            titre=request.POST.get('titre'),
            auteur=request.POST.get('auteur'),
            description=request.POST.get('description'),
            date_publication=request.POST.get('date_publication'),
            image=request.FILES.get('image')
        )
        return redirect('liste_livres')
    # Utilisation stricte de ton fichier formulaire.html
    return render(request, 'livres/formulaire.html')

# 4. Modifier un livre
def modifier_livre(request, pk):
    livre = get_object_or_404(Livre, pk=pk)
    if request.method == "POST":
        livre.titre = request.POST.get('titre')
        livre.auteur = request.POST.get('auteur')
        livre.description = request.POST.get('description')
        livre.date_publication = request.POST.get('date_publication')
        if request.FILES.get('image'):
            livre.image = request.FILES.get('image')
        livre.save()
        return redirect('liste_livres')
    return render(request, 'livres/formulaire.html', {'livre': livre})

# 5. Supprimer un livre
def supprimer_livre(request, pk):
    livre = get_object_or_404(Livre, pk=pk)
    if request.method == "POST":
        livre.delete()
        return redirect('liste_livres')
    # Utilisation stricte de ton fichier supprimer.html
    return render(request, 'livres/supprimer.html', {'livre': livre})