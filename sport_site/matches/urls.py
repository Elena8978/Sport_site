from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('matches/', views.matches_list, name='matches_list'),
    path('matches/live/', views.live_matches, name='live_matches'),
    path('matches/future/', views.future_matches, name='future_matches'),
    path('matches/<int:id>/', views.match_detail, name='match_detail'),
    path('matches/create/', views.match_create, name='match_create'),
    path('matches/edit/<int:id>/', views.match_edit, name='match_edit'),
    path('matches/delete/<int:id>/', views.match_delete, name='match_delete'),  # НОВЫЙ
    path('tournaments/', views.tournaments_list, name='tournaments_list'),
    path('tournaments/<int:id>/', views.tournament_detail, name='tournament_detail'),
    path('tournaments/create/', views.tournament_create, name='tournament_create'),
    path('tournaments/edit/<int:id>/', views.tournament_edit, name='tournament_edit'),
    path('tournaments/delete/<int:id>/', views.tournament_delete, name='tournament_delete'),  # НОВЫЙ
]