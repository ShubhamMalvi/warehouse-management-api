from django.core.management.base import BaseCommand
from warehouse.models import WarehouseLocation


class Command(BaseCommand):
    help = "Create the 5x5 warehouse grid"

    def handle(self, *args, **options):
        created_count = 0

        for row in range(1, 6):
            for column in range(1, 6):
                code = f"{chr(64 + column)}{row}"

                _, created = WarehouseLocation.objects.update_or_create(
                    code=code,
                    defaults={
                        "row": row,
                        "column": column,
                        "is_transfer_point": code == "A1",
                    },
                )

                if created:
                    created_count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"{created_count} new locations created."
            )
        )

        self.stdout.write(
            self.style.SUCCESS(
                f"Total locations: {WarehouseLocation.objects.count()}"
            )
        )