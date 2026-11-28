
from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase
from rest_framework import status

from pallets.models import Pallet
from warehouse.models import WarehouseLocation, Shuttle

User = get_user_model()


class DashboardStatisticsTests(APITestCase):

    def setUp(self):
        self.admin = User.objects.create_user(
            username="dashboardadmin",
            password="TestAdmin@12345",
            role="ADMIN",
        )

        for row in range(1, 6):
            for column in range(1, 6):
                code = f"{chr(64 + column)}{row}"

                WarehouseLocation.objects.create(
                    code=code,
                    row=row,
                    column=column,
                    is_transfer_point=(code == "A1"),
                )

        self.storage_location = WarehouseLocation.objects.get(code="B1")

        Shuttle.objects.create(
            identifier="TEST-SHUTTLE-001",
            status="IDLE",
            battery_percentage=100,
        )

    def test_dashboard_returns_correct_initial_statistics(self):
        self.client.force_authenticate(user=self.admin)

        response = self.client.get("/api/dashboard/stats/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["total_locations"], 24)
        self.assertEqual(response.data["occupied_locations"], 0)
        self.assertEqual(response.data["free_locations"], 24)
        self.assertEqual(response.data["total_pallets"], 0)
        self.assertEqual(response.data["total_shuttles"], 1)

    def test_dashboard_updates_occupancy_after_loading_pallet(self):
        Pallet.objects.create(
            pallet_number="PAL-DASH-001",
            barcode="BC-DASH-001",
            product_name="Test Monitor",
            quantity=2,
            location=self.storage_location,
            status=Pallet.Status.IN_STOCK,
            created_by=self.admin,
        )

        self.client.force_authenticate(user=self.admin)

        response = self.client.get("/api/dashboard/stats/")

        self.assertEqual(response.data["occupied_locations"], 1)
        self.assertEqual(response.data["free_locations"], 23)
        self.assertEqual(response.data["total_pallets"], 1)
