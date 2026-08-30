from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from django.utils import timezone
from .models import Match
from .models import Match, SportTournament

def index(request):
    return HttpResponse("Hello, world. You're at the matches index.")

def matches_list(request):
    matches = Match.objects.all().order_by('-start_time')
    return render(request, 'matches/matches_list.html', {'matches': matches})

def match_detail(request, id):
    match = get_object_or_404(Match, id=id)
    return render(request, 'matches/match_detail.html', {'match': match})

def live_matches(request):
    now = timezone.now()
    live_matches = Match.objects.filter(
        start_time__lte=now,  
        end_time__gte=now     
    ).order_by('start_time')  
    return render(request, 'matches/live_matches.html', {'matches': live_matches})

def future_matches(request):
    now = timezone.now()
    future_matches = Match.objects.filter(
        start_time__gt=now   
    ).order_by('start_time')  
    return render(request, 'matches/future_matches.html', {'matches': future_matches})

def tournaments_list(request):
    tournaments = SportTournament.objects.all().order_by('-start_date')
    return render(request, 'matches/tournaments_list.html', {'tournaments': tournaments})

def tournament_detail(request, id):
    tournament = get_object_or_404(SportTournament, id=id)
    matches = tournament.matches.all().order_by('start_time')
    return render(request, 'matches/tournament_detail.html', {
        'tournament': tournament,
        'matches': matches
    })
