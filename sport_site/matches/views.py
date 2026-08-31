from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse, HttpResponseForbidden
from django.utils import timezone
from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from .models import Match, SportTournament
from .forms import MatchForm, TournamentForm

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

def is_admin(user):
    """Проверка, является ли пользователь администратором"""
    return user.is_authenticated and user.is_staff


@login_required
@user_passes_test(is_admin)
def match_create(request):
    if request.method == 'POST':
        form = MatchForm(request.POST)
        if form.is_valid():
            match = form.save()
            messages.success(request, f'Матч "{match.team1} vs {match.team2}" успешно создан!')
            return redirect('match_detail', id=match.id)
    else:
        form = MatchForm()
    
    return render(request, 'matches/match_form.html', {'form': form, 'action': 'create'})

@login_required
@user_passes_test(is_admin)
def match_edit(request, id):
    match = get_object_or_404(Match, id=id)
    
    if request.method == 'POST':
        form = MatchForm(request.POST, instance=match)
        if form.is_valid():
            match = form.save()
            messages.success(request, f'Матч "{match.team1} vs {match.team2}" успешно обновлен!')
            return redirect('match_detail', id=match.id)
    else:
        form = MatchForm(instance=match)
    
    return render(request, 'matches/match_form.html', {'form': form, 'action': 'edit', 'match': match})

@login_required
@user_passes_test(is_admin)
def match_delete(request, id):
    match = get_object_or_404(Match, id=id)
    match_title = f"{match.team1} vs {match.team2}"
    
    if request.method == 'POST':
        match.delete()
        messages.success(request, f'Матч "{match_title}" успешно удален!')
        return redirect('matches_list')
    
    return render(request, 'matches/match_confirm_delete.html', {'match': match})

@login_required
@user_passes_test(is_admin)
def tournament_create(request):
    if request.method == 'POST':
        form = TournamentForm(request.POST)
        if form.is_valid():
            tournament = form.save()
            messages.success(request, f'Турнир "{tournament.name}" успешно создан!')
            return redirect('tournament_detail', id=tournament.id)
    else:
        form = TournamentForm()
    
    return render(request, 'matches/tournament_form.html', {'form': form, 'action': 'create'})

@login_required
@user_passes_test(is_admin)
def tournament_edit(request, id):
    tournament = get_object_or_404(SportTournament, id=id)
    
    if request.method == 'POST':
        form = TournamentForm(request.POST, instance=tournament)
        if form.is_valid():
            tournament = form.save()
            messages.success(request, f'Турнир "{tournament.name}" успешно обновлен!')
            return redirect('tournament_detail', id=tournament.id)
    else:
        form = TournamentForm(instance=tournament)
    
    return render(request, 'matches/tournament_form.html', {'form': form, 'action': 'edit', 'tournament': tournament})

@login_required
@user_passes_test(is_admin)
def tournament_delete(request, id):
    tournament = get_object_or_404(SportTournament, id=id)
    tournament_name = tournament.name
    
    if request.method == 'POST':
        tournament.delete()
        messages.success(request, f'Турнир "{tournament_name}" успешно удален!')
        return redirect('tournaments_list')
    
    return render(request, 'matches/tournament_confirm_delete.html', {'tournament': tournament})