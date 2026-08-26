from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('matches/', views.matches_list, name='matches_list'),
    path('matches/<int:id>/', views.match_detail, name='match_detail'),
]