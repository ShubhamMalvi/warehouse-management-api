
from datetime import timedelta

from django.core.management.base import BaseCommand
from django.utils import timezone

from dashboard.models import OccupancyHistory


class Command(BaseCommand):
    help = "Create clearly documented demo occupancy history."

    def handle(self, *args, **options):
        today = timezone.localdate()

        # Synthetic demonstration values for the previous six days.
        demo_occupancy = [8, 10, 7, 12, 9, 6]

        for days_ago, occupied in enumerate(
            reversed(demo_occupancy), start=1
        ):
            record_date = today - timedelta(days=days_ago)

            OccupancyHistory.objects.update_or_create(
                date=record_date,
                defaults={
                    "occupied_count": occupied,
                    "free_count": 24 - occupied,
                },
            )

        self.stdout.write(
            self.style.SUCCESS(
                "Six days of synthetic demo occupancy history created. "
                "Today's actual snapshot was not changed."
            )
        )
