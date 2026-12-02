from django.core.paginator import Paginator
from django.shortcuts import render

from .models import Actualites


def liste_actualites(request):
    actualites = Paginator(Actualites.objects.all(), 9).get_page(request.GET.get('page'))
    return render(request, 'fespacoapp/actualites/liste.html', {'actualites': actualites})