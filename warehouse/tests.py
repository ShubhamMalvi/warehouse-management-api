
from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase
from rest_framework import status

from warehouse.models import WarehouseLocation

User = get_user_model()


class WarehouseLayoutTests(APITestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username="warehouseauditor",
            password="TestAuditor@12345",
            role="AUDITOR",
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

    def test_warehouse_returns_25_locations(self):
        self.client.force_authenticate(user=self.user)

        response = self.client.get("/api/warehouse/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 25)

    def test_warehouse_has_one_transfer_point(self):
        self.client.force_authenticate(user=self.user)

        response = self.client.get("/api/warehouse/")

        transfer_points = [
            location for location in response.data
            if location["occupancy_status"] == "TRANSFER_POINT"
        ]

        self.assertEqual(len(transfer_points), 1)
        self.assertEqual(transfer_points[0]["code"], "A1")

    def test_warehouse_has_24_free_storage_locations(self):
        self.client.force_authenticate(user=self.user)

        response = self.client.get("/api/warehouse/")

        free_locations = [
            location for location in response.data
            if location["occupancy_status"] == "FREE"
        ]

        self.assertEqual(len(free_locations), 24)

    def test_warehouse_requires_authentication(self):
        response = self.client.get("/api/warehouse/")

        self.assertEqual(
            response.status_code,
            status.HTTP_401_UNAUTHORIZED,
        )
