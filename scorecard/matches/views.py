from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, get_object_or_404
from .models import Match

def match_list(request):
    query = request.GET.get('q', '')
    if query:
        matches = Match.objects.filter(team1__icontains=query) | Match.objects.filter(team2__icontains=query)
    else:
        matches = Match.objects.all().order_by('-date')
    return render(request, 'matches/match_list.html', {'matches': matches, 'query': query})


def match_detail(request, pk):
    match = get_object_or_404(Match, pk=pk)
    innings_list = match.innings.all()
    return render(request, 'matches/match_detail.html', {
        'match': match,
        'innings_list': innings_list,
    })
