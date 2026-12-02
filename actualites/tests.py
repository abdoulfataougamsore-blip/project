from django.test import TestCase
from django.urls import reverse

from .models import Actualites


class ActualitesPublicTests(TestCase):
    def test_liste_actualites_affiche_les_articles(self):
        Actualites.objects.create(
            titre='Ouverture du festival',
            contenu='La cérémonie d’ouverture est annoncée.',
        )

        response = self.client.get(reverse('liste_actualites'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Ouverture du festival')
        self.assertTemplateUsed(response, 'fespacoapp/actualites/liste.html')

    def test_liste_actualites_affiche_un_message_si_vide(self):
        response = self.client.get(reverse('liste_actualites'))

        self.assertContains(response, 'Aucune actualité publiée.')
