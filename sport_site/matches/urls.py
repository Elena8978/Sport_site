from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('matches/', views.matches_list, name='matches_list'),
    path('matches/live/', views.live_matches, name='live_matches'),  
    path('matches/future/', views.future_matches, name='future_matches'), 
    path('matches/<int:id>/', views.match_detail, name='match_detail'),
    path('tournaments/', views.tournaments_list, name='tournaments_list'),
    path('tournaments/<int:id>/', views.tournament_detail, name='tournament_detail'),
]