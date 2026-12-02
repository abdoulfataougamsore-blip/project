from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Count
from django.shortcuts import render

from artistes.models import Artiste, PalmaresArtiste, PrixArtiste
# Décommente et adapte selon les noms exacts dans l'app films :
# from django.db.models import Sum
# from films.models import Edition, Film, Projection


@staff_member_required
def dashboard(request):
    # --- Statistiques globales Artistes ---
    total_artistes = Artiste.objects.count()
    total_realisateurs = Artiste.objects.filter(est_realisateur=True).count()
    total_acteurs = Artiste.objects.filter(est_acteur=True).count()
    artistes_hommes = Artiste.objects.filter(sexe='M').count()
    artistes_femmes = Artiste.objects.filter(sexe='F').count()

    total_prix_acteurs = PrixArtiste.objects.count()
    total_palmares = PalmaresArtiste.objects.count()

    top_nationalites = (
        Artiste.objects.values('nationalite')
        .annotate(total=Count('id'))
        .order_by('-total')[:5]
    )

    # --- Édition active / sélectionnée (à activer avec films.Edition) ---
    # editions = Edition.objects.order_by('-annee_edition')
    # edition_id = request.GET.get('edition')
    # if edition_id:
    #     edition_active = editions.filter(pk=edition_id).first() or editions.first()
    # else:
    #     edition_active = editions.first()

    # --- Statistiques Films & Projections (à activer selon les modèles) ---
    # total_films = Film.objects.count()
    # films_projetes = Projection.objects.values('film').distinct().count()
    # total_projections = Projection.objects.count()
    # frequentation_totale = Projection.objects.aggregate(total=Sum('nombre_spectateurs'))['total'] or 0

    context = {
        'total_artistes': total_artistes,
        'total_realisateurs': total_realisateurs,
        'total_acteurs': total_acteurs,
        'artistes_hommes': artistes_hommes,
        'artistes_femmes': artistes_femmes,
        'total_prix_acteurs': total_prix_acteurs,
        'total_palmares': total_palmares,
        'top_nationalites': top_nationalites,
        'editions': [],
        'edition_active': None,
        'total_films': 0,
        'films_projetes': 0,
        'total_projections': 0,
        'frequentation_totale': 0,
    }
    return render(request, 'tab_bord/dashboard.html', context)