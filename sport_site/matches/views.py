from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from django.utils import timezone
from .models import Match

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
