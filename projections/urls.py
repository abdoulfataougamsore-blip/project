from django.urls import path
from . import views


app_name = 'projections'
urlpatterns = [
    path('', views.ProjectionListView.as_view(), name='liste'),
    path('ajouter/', views.ProjectionCreateView.as_view(), name='ajouter'),
    path('<int:pk>/', views.ProjectionDetailView.as_view(), name='detail'),
    path('<int:pk>/modifier/', views.ProjectionUpdateView.as_view(), name='modifier'),
    path('<int:pk>/supprimer/', views.ProjectionDeleteView.as_view(), name='supprimer'),
]