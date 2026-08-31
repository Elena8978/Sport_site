from django import forms
from django.utils import timezone
from .models import Match, SportTournament, Player

class MatchForm(forms.ModelForm):
    class Meta:
        model = Match
        fields = ['location', 'start_time', 'end_time', 'team1', 'team2', 
                  'score_team1', 'score_team2', 'tournament']
        widgets = {
            'start_time': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'end_time': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'location': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Введите место проведения'}),
            'team1': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Команда 1'}),
            'team2': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Команда 2'}),
            'score_team1': forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
            'score_team2': forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
            'tournament': forms.Select(attrs={'class': 'form-control'}),
        }
        labels = {
            'location': 'Локация',
            'start_time': 'Время начала',
            'end_time': 'Время окончания',
            'team1': 'Команда 1',
            'team2': 'Команда 2',
            'score_team1': 'Счет команды 1',
            'score_team2': 'Счет команды 2',
            'tournament': 'Турнир',
        }

    def clean(self):
        cleaned_data = super().clean()
        start_time = cleaned_data.get('start_time')
        end_time = cleaned_data.get('end_time')
        
        if start_time and end_time and end_time < start_time:
            raise forms.ValidationError("Время окончания не может быть раньше времени начала!")
        
        return cleaned_data


class TournamentForm(forms.ModelForm):
    class Meta:
        model = SportTournament
        fields = ['name', 'start_date', 'end_date']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Название турнира'}),
            'start_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'end_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
        }
        labels = {
            'name': 'Название турнира',
            'start_date': 'Дата начала',
            'end_date': 'Дата окончания',
        }

    def clean(self):
        cleaned_data = super().clean()
        start_date = cleaned_data.get('start_date')
        end_date = cleaned_data.get('end_date')
        
        if start_date and end_date and end_date < start_date:
            raise forms.ValidationError("Дата окончания не может быть раньше даты начала!")
        
        return cleaned_data