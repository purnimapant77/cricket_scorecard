from django.db import models

class Match(models.Model):
    team1 = models.CharField(max_length=100)
    team2 = models.CharField(max_length=100)
    date = models.DateField()
    venue = models.CharField(max_length=200)
    result = models.CharField(max_length=200)
    class Meta:
        verbose_name_plural = "Matches"
    def __str__(self):
        return f"{self.team1} vs {self.team2} ({self.date})"

class Innings(models.Model):
    match = models.ForeignKey(Match, on_delete=models.CASCADE, related_name='innings')
    batting_team = models.CharField(max_length=100)
    total_runs = models.IntegerField(default=0)
    wickets = models.IntegerField(default=0)
    overs = models.DecimalField(max_digits=4, decimal_places=1)
    extras = models.IntegerField(default=0)
    class Meta:
        verbose_name_plural = "Innings"
    def __str__(self):
        return f"{self.batting_team} innings - {self.match}"


class BattingEntry(models.Model):
    innings = models.ForeignKey(Innings, on_delete=models.CASCADE, related_name='batting')
    player_name = models.CharField(max_length=100)
    runs = models.IntegerField(default=0)
    balls = models.IntegerField(default=0)
    fours = models.IntegerField(default=0)
    sixes = models.IntegerField(default=0)
    dismissal = models.CharField(max_length=200, blank=True)
    def __str__(self):
        return f"{self.player_name} - {self.runs}({self.balls})"


class BowlingEntry(models.Model):
    innings = models.ForeignKey(Innings, on_delete=models.CASCADE, related_name='bowling')
    player_name = models.CharField(max_length=100)
    overs = models.DecimalField(max_digits=4, decimal_places=1)
    maidens = models.IntegerField(default=0)
    runs = models.IntegerField(default=0)
    wickets = models.IntegerField(default=0)
    def __str__(self):
        return f"{self.player_name} - {self.wickets}/{self.runs}"
    
    
class BattingEntry(models.Model):
    innings = models.ForeignKey(Innings, on_delete=models.CASCADE, related_name='batting')
    player_name = models.CharField(max_length=100)
    runs = models.IntegerField(default=0)
    balls = models.IntegerField(default=0)
    fours = models.IntegerField(default=0)
    sixes = models.IntegerField(default=0)
    dismissal = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return f"{self.player_name} - {self.runs}({self.balls})"

    @property
    def strike_rate(self):
        if self.balls > 0:
            return round((self.runs / self.balls) * 100, 2)
        return 0


class BowlingEntry(models.Model):
    innings = models.ForeignKey(Innings, on_delete=models.CASCADE, related_name='bowling')
    player_name = models.CharField(max_length=100)
    overs = models.DecimalField(max_digits=4, decimal_places=1)
    maidens = models.IntegerField(default=0)
    runs = models.IntegerField(default=0)
    wickets = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.player_name} - {self.wickets}/{self.runs}"

    @property
    def economy(self):
        if self.overs > 0:
            return round(self.runs / float(self.overs), 2)
        return 0