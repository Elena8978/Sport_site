from django.contrib import admin
from .models import Match, Player

@admin.register(Match)
class MatchAdmin(admin.ModelAdmin):
    list_display = ('location', 'team1', 'team2', 'score_team1', 'score_team2', 'winner', 'start_time')
    list_filter = ('location', 'start_time')
    search_fields = ('location', 'team1', 'team2')
    readonly_fields = ('winner',)

@admin.register(Player)
class PlayerAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'age', 'team')
    list_filter = ('team', 'age')
    search_fields = ('first_name', 'last_name', 'team')