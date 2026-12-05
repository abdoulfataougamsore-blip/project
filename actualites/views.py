from django.core.paginator import Paginator
from django.shortcuts import render
from django.shortcuts import render, get_object_or_404

from .models import Actualites


def liste_actualites(request):
    actualites = Paginator(Actualites.objects.all().order_by('-date_publication'), 9).get_page(request.GET.get('page'))
    return render(request, 'fespacoapp/actualites/liste.html', {'actualites': actualites})

def detail_actualite(request, pk):
    actualite = get_object_or_404(Actualites, pk=pk)
    return render(request, 'fespacoapp/actualites/detail.html', {'actualite': actualite})