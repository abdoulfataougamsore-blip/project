from django.db.models import Count, Sum
from django.shortcuts import render

from artistes.models import Artiste, PalmaresArtiste, PrixArtiste
from films.models import Edition, Film
from projections.models import Projection


def dashboard(request):
    # --- Choix de l'édition (facultatif) ---
    editions = Edition.objects.order_by('-annee_edition')
    edition_active = None
    edition_id = request.GET.get('edition', '')
    if edition_id.isdigit():
        edition_active = editions.filter(pk=int(edition_id)).first()

    # --- Projections, filtrées par la période de l'édition si on en a choisi une ---
    projections = Projection.objects.all()
    if edition_active:
        projections = projections.filter(
            date_debut__date__range=(edition_active.date_debut, edition_active.date_fin)
        )

    # --- Statistiques Films et Projections ---
    total_films = Film.objects.count()
    films_projetes = projections.values('film').distinct().count()
    total_projections = projections.count()
    frequentation_totale = projections.aggregate(total=Sum('spectateurs'))['total'] or 0

    # --- Statistiques globales Artistes (inchangées) ---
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

    context = {
        'total_artistes': total_artistes,
        'total_realisateurs': total_realisateurs,
        'total_acteurs': total_acteurs,
        'artistes_hommes': artistes_hommes,
        'artistes_femmes': artistes_femmes,
        'total_prix_acteurs': total_prix_acteurs,
        'total_palmares': total_palmares,
        'top_nationalites': top_nationalites,
        'editions': editions,
        'edition_active': edition_active,
        'total_films': total_films,
        'films_projetes': films_projetes,
        'total_projections': total_projections,
        'frequentation_totale': frequentation_totale,
    }
    return render(request, 'tab_bord/dashboard.html', context)