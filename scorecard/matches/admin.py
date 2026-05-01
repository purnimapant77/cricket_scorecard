from django.contrib import admin
from .models import Match, Innings, BattingEntry, BowlingEntry

class BattingEntryInline(admin.TabularInline):
    model = BattingEntry
    extra = 6

class BowlingEntryInline(admin.TabularInline):
    model = BowlingEntry
    extra = 4

class InningsInline(admin.StackedInline):
    model = Innings
    extra = 2

@admin.register(Match)
class MatchAdmin(admin.ModelAdmin):
    inlines = [InningsInline]

@admin.register(Innings)
class InningsAdmin(admin.ModelAdmin):
    inlines = [BattingEntryInline, BowlingEntryInline]