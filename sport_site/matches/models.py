from django.db import models
from django.utils import timezone

class Player(models.Model):
    
    first_name = models.CharField(max_length=100, verbose_name="Имя")
    last_name = models.CharField(max_length=100, verbose_name="Фамилия")
    age = models.IntegerField(verbose_name="Возраст")
    team = models.CharField(max_length=100, verbose_name="Команда")
    
    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.team})"
    
    class Meta:
        verbose_name = "Игрок"
        verbose_name_plural = "Игроки"


class SportTournament(models.Model):
    name = models.CharField(max_length=200, verbose_name="Название турнира")
    start_date = models.DateField(verbose_name="Дата начала")
    end_date = models.DateField(verbose_name="Дата окончания")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Турнир"
        verbose_name_plural = "Турниры"
    def get_finished_matches_count(self):
        now = timezone.now()
        return self.matches.filter(end_time__lt=now).count()


class Match(models.Model):
    
    location = models.CharField(max_length=255, verbose_name="Локация")
    start_time = models.DateTimeField(verbose_name="Время начала")
    end_time = models.DateTimeField(verbose_name="Время окончания", null=True, blank=True)
    team1 = models.CharField(max_length=100, verbose_name="Команда 1")
    team2 = models.CharField(max_length=100, verbose_name="Команда 2")
    score_team1 = models.IntegerField(default=0, verbose_name="Счет команды 1")
    score_team2 = models.IntegerField(default=0, verbose_name="Счет команды 2")
    winner = models.CharField(max_length=100, verbose_name="Победитель", null=True, blank=True)
    tournament = models.ForeignKey(
        SportTournament, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True, 
        related_name='matches', 
        verbose_name="Турнир"
    )
    
    def __str__(self):
        return f"{self.team1} vs {self.team2} - {self.location}"
    
    def save(self, *args, **kwargs):
        
        if self.score_team1 > self.score_team2:
            self.winner = self.team1
        elif self.score_team2 > self.score_team1:
            self.winner = self.team2
        else:
            self.winner = "Ничья"
        super().save(*args, **kwargs)
    
    def get_status(self):
        now = timezone.now()
        if self.end_time and self.end_time < now:
            return 'finished'
        elif self.start_time <= now:
            return 'live'
        else:
            return 'future'
    
    class Meta:
        verbose_name = "Матч"
        verbose_name_plural = "Матчи"