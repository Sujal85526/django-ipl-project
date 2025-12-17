from django.shortcuts import render
from django.http import JsonResponse
from django.db.models import Count, Sum, F, FloatField
from django.db.models.functions import Cast

from .models import Match, Delivery

# Create your views here.

def matches_per_year(request):
    qs = (
        Match.objects
        .values("season")
        .annotate(matches=Count("id"))
        .order_by("season")
    )

    data = {row["season"]: row["matches"] for row in qs}
    return JsonResponse(data)

def wins_per_team_per_year(request):
    qs = (
        Match.objects
        .exclude(winner__isnull=True)
        .exclude(winner="")
        .values("season", "winner")
        .annotate(wins=Count("id"))
        .order_by("season", "winner")
    )

    result = {}
    for row in qs:
        season = str(row["season"])
        team = row["winner"]
        result.setdefault(season, {})
        result[season][team] = row["wins"]

    return JsonResponse(result)

def extras_per_team_2016(request):
    qs = (
        Delivery.objects
        .filter(match__season=2016)
        .values("bowling_team")
        .annotate(extra_runs=Sum("extra_runs"))
        .order_by("bowling_team")
    )

    data = {row["bowling_team"]: row["extra_runs"] for row in qs}
    return JsonResponse(data)

def top_economical_bowlers_2015(request):
    qs = (
        Delivery.objects
        .filter(match__season=2015)
        .values("bowler")
        .annotate(
            runs=Sum("total_runs"),
            balls=Count("id"),  # simple count of deliveries
        )
        .filter(balls__gt=0)
    )

    # compute economy in Python for clarity
    stats = []
    for row in qs:
        economy = 6 * row["runs"] / row["balls"]
        stats.append({"bowler": row["bowler"], "economy": round(economy, 2)})

    stats.sort(key=lambda x: x["economy"])
    top_10 = stats[:10]

    return JsonResponse(top_10, safe=False)

def matches_per_year_chart(request):
    return render(request, "ipl/matches_per_year.html")

def wins_per_team_per_year_chart(request):
    return render(request, "ipl/wins_per_team_per_year.html")

def extras_per_team_2016_chart(request):
    return render(request, "ipl/extras_per_team_2016.html")

def top_economical_bowlers_2015_chart(request):
    return render(request, "ipl/top_economical_bowlers_2015.html")

def home(request):
    return render(request, "ipl/home.html")