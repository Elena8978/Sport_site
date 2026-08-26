from django.contrib import admin
from .models import Match, Player, SportTournament 

@admin.register(Match)
class MatchAdmin(admin.ModelAdmin):
    list_display = ('location', 'team1', 'team2', 'score_team1', 'score_team2', 'winner', 'start_time', 'tournament') 
    list_filter = ('location', 'start_time', 'tournament')  
    search_fields = ('location', 'team1', 'team2', 'tournament__name')  
    readonly_fields = ('winner',)

@admin.register(Player)
class PlayerAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'age', 'team')
    list_filter = ('team', 'age')
    search_fields = ('first_name', 'last_name', 'team')

@admin.register(SportTournament)  
class SportTournamentAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'start_date', 'end_date')
    list_filter = ('start_date', 'end_date')
    search_fields = ('name',)