from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import RedirectView

urlpatterns = [
    path('', RedirectView.as_view(pattern_name='liste_actualites'), name='accueil'),
    path('admin/', admin.site.urls),
    path('films/', include('films.urls')),
    path('galerie/', include('galerie.urls')),
    path('artistes/', include('artistes.urls')),
    path('projections/', include('projections.urls')),
    path('actualites/', include('actualites.urls')),
    path('tab_bord/', include('tab_bord.urls')),
]

if settings.DEBUG:
     urlpatterns = urlpatterns + static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )
    