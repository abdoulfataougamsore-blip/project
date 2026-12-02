from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.admin.views.decorators import staff_member_required
from .models import Film, Edition, PrixFilm, PalmaresFilm
from .forms import FilmForm
from django.contrib.auth.decorators import login_required

#affichage de formulaire et ajout si les donnees sont valides
@staff_member_required
def ajouter_film(request):
    if request.method == "POST":
        form = FilmForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("liste_films")
    else:
        form = FilmForm()
    return render(request,"films/ajouter_film.html",{"form":form})

#recupere tous les films et les affiche dans la page liste_film.html
def liste_films(request):
    films = Film.objects.all()
    q = request.GET.get("q")
    if q:
        films = films.filter(titre__icontains=q)
    return render(request, "films/liste_films.html",{"films":films, "q": q}) 

#Affichage des details des films
def detail_film(request,id):
    film = get_object_or_404(Film,id=id)
    return render(request,"films/detail_film.html",{"film":film})

@login_required
def modifier_film(request,id):
    #Recupertion du film existant
    film = get_object_or_404(Film,id=id)
    if request.method == "POST":
        form = FilmForm(request.POST,instance=film)
        if form.is_valid():
            form.save()
            return redirect("detail_film", id=film.id)
    else:
        form = FilmForm(instance=film)
    return render(request,"films/modifier_film.html",{"form":form, "film":film })

@login_required
def supprimer_film(request,id):
    film = get_object_or_404(Film,id=id)
    if request.method == "POST":
        film.delete()
        return redirect("liste_films")
    return render(request,"films/supprimer_film.html",{"film": film})






