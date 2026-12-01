from django.urls import path
from . import views

app_name = 'tab_bord'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
]