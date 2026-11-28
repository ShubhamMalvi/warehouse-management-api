
from django.core.management.base import BaseCommand
from django.utils import timezone

from warehouse.models import WarehouseLocation
from pallets.models import Pallet
from dashboard.models import OccupancyHistory


class Command(BaseCommand):
    help = "Record the warehouse's actual daily occupancy."

    def handle(self, *args, **options):
        today = timezone.localdate()

        total_locations = WarehouseLocation.objects.filter(
            is_transfer_point=False
        ).count()

        occupied_count = Pallet.objects.filter(
            status=Pallet.Status.IN_STOCK,
            location__isnull=False
        ).count()

        free_count = total_locations - occupied_count

        OccupancyHistory.objects.update_or_create(
            date=today,
            defaults={
                "occupied_count": occupied_count,
                "free_count": free_count,
            },
        )

        self.stdout.write(
            self.style.SUCCESS(
                f"Occupancy recorded for {today}: "
                f"{occupied_count} occupied, {free_count} free."
            )
        )
