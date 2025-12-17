from django.urls import path
from . import views

urlpatterns = [
    path("api/matches-per-year/", views.matches_per_year, name="matches_per_year"),
    path("api/wins-per-team-per-year/", views.wins_per_team_per_year, name="wins_per_team_per_year"),
    path("api/extras-per-team-2016/", views.extras_per_team_2016, name="extras_per_team_2016"),
    path("api/top-economical-bowlers-2015/", views.top_economical_bowlers_2015, name="top_economical_bowlers_2015"),
]

from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    # JSON APIs
    path("api/matches-per-year/", views.matches_per_year, name="matches_per_year"),
    path("api/wins-per-team-per-year/", views.wins_per_team_per_year, name="wins_per_team_per_year"),
    path("api/extras-per-team-2016/", views.extras_per_team_2016, name="extras_per_team_2016"),
    path("api/top-economical-bowlers-2015/", views.top_economical_bowlers_2015, name="top_economical_bowlers_2015"),

    # Chart page
    path("charts/matches-per-year/", 
         views.matches_per_year_chart, 
         name="matches_per_year_chart"),
    path("charts/wins-per-team-per-year/", 
         views.wins_per_team_per_year_chart,
         name="wins_per_team_per_year_chart"),
    path("charts/extras-per-team-2016/", 
         views.extras_per_team_2016_chart,
         name="extras_per_team_2016_chart"),
    path("charts/top-economical-bowlers-2015/", 
         views.top_economical_bowlers_2015_chart,
         name="top_economical_bowlers_2015_chart"),


]
