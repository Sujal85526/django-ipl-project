import csv
import os

from django.core.management.base import BaseCommand
from django.db import transaction

from ipl.models import Match, Delivery


class Command(BaseCommand):
    help = "Load IPL matches and deliveries from CSV into the database"

    def add_arguments(self, parser):
        parser.add_argument(
            "--matches",
            default="ipl/data/matches.csv",
            help="Path to matches.csv",
        )
        parser.add_argument(
            "--deliveries",
            default="ipl/data/deliveries.csv",
            help="Path to deliveries.csv",
        )

    def handle(self, *args, **options):
        matches_path = options["matches"]
        deliveries_path = options["deliveries"]

        if not os.path.exists(matches_path):
            self.stderr.write(self.style.ERROR(f"Matches file not found: {matches_path}"))
            return

        if not os.path.exists(deliveries_path):
            self.stderr.write(self.style.ERROR(f"Deliveries file not found: {deliveries_path}"))
            return

        self.stdout.write("Starting IPL data import...")

        with transaction.atomic():
            self._load_matches(matches_path)
            self._load_deliveries(deliveries_path)

        self.stdout.write(self.style.SUCCESS("IPL data import completed successfully."))

    def _load_matches(self, path):
        self.stdout.write(f"Loading matches from {path}...")
        Match.objects.all().delete()

        with open(path, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            matches = []
            for row in reader:
                matches.append(
                    Match(
                        id=int(row["id"]),
                        season=int(row["season"]),
                        city=row["city"] or None,
                        date=row["date"],  # ISO format YYYY-MM-DD fits DateField
                        team1=row["team1"],
                        team2=row["team2"],
                        toss_winner=row["toss_winner"],
                        toss_decision=row["toss_decision"],
                        result=row["result"],
                        dl_applied=int(row["dl_applied"]),
                        winner=row["winner"] or None,
                        win_by_runs=int(row["win_by_runs"]),
                        win_by_wickets=int(row["win_by_wickets"]),
                        player_of_match=row["player_of_match"] or None,
                        venue=row["venue"],
                        umpire1=row["umpire1"] or None,
                        umpire2=row["umpire2"] or None,
                        umpire3=row["umpire3"] or None,
                    )
                )

        Match.objects.bulk_create(matches, batch_size=1000)

    def _load_deliveries(self, path):
        self.stdout.write(f"Loading deliveries from {path}...")
        Delivery.objects.all().delete()

        with open(path, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            deliveries = []
            for row in reader:
                deliveries.append(
                    Delivery(
                        match_id=int(row["match_id"]),
                        inning=int(row["inning"]),
                        batting_team=row["batting_team"],
                        bowling_team=row["bowling_team"],
                        over=int(row["over"]),
                        ball=int(row["ball"]),
                        batsman=row["batsman"],
                        non_striker=row["non_striker"],
                        bowler=row["bowler"],
                        is_super_over=int(row["is_super_over"]),
                        wide_runs=int(row["wide_runs"]),
                        bye_runs=int(row["bye_runs"]),
                        legbye_runs=int(row["legbye_runs"]),
                        noball_runs=int(row["noball_runs"]),
                        penalty_runs=int(row["penalty_runs"]),
                        batsman_runs=int(row["batsman_runs"]),
                        extra_runs=int(row["extra_runs"]),
                        total_runs=int(row["total_runs"]),
                        player_dismissed=row["player_dismissed"] or None,
                        dismissal_kind=row["dismissal_kind"] or None,
                        fielder=row["fielder"] or None,
                    )
                )

        Delivery.objects.bulk_create(deliveries, batch_size=5000)
