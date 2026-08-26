from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from .models import Match

def index(request):
    return HttpResponse("Hello, world. You're at the matches index.")

def matches_list(request):
    matches = Match.objects.all()
    return render(request, 'matches/matches_list.html', {'matches': matches})

def match_detail(request, id):
    match = get_object_or_404(Match, id=id)
    return render(request, 'matches/match_detail.html', {'match': match})
