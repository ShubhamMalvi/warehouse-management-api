
from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase
from rest_framework import status

from pallets.models import Pallet
from warehouse.models import WarehouseLocation

User = get_user_model()


class PalletManagementTests(APITestCase):

    def setUp(self):
        self.admin = User.objects.create_user(
            username="palletadmin",
            password="TestAdmin@12345",
            role="ADMIN",
        )

        self.auditor = User.objects.create_user(
            username="palletauditor",
            password="TestAuditor@12345",
            role="AUDITOR",
        )

        self.technician = User.objects.create_user(
            username="pallettechnician",
            password="TestTechnician@12345",
            role="TECHNICIAN",
        )

        self.transfer = WarehouseLocation.objects.create(
            code="A1",
            row=1,
            column=1,
            is_transfer_point=True,
        )

        self.location_b1 = WarehouseLocation.objects.create(
            code="B1",
            row=1,
            column=2,
            is_transfer_point=False,
        )

        self.location_c1 = WarehouseLocation.objects.create(
            code="C1",
            row=1,
            column=3,
            is_transfer_point=False,
        )

    def pallet_payload(self, number="PAL-TEST-001", location=None):
        return {
            "pallet_number": number,
            "barcode": f"BC-{number}",
            "product_name": "Test Laptop",
            "quantity": 10,
            "location": location or self.location_b1.id,
        }

    def test_technician_can_load_pallet(self):
        self.client.force_authenticate(user=self.technician)

        response = self.client.post(
            "/api/pallets/",
            self.pallet_payload(),
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["status"], "IN_STOCK")
        self.assertEqual(response.data["location_code"], "B1")

    def test_admin_can_load_pallet(self):
        self.client.force_authenticate(user=self.admin)

        response = self.client.post(
            "/api/pallets/",
            self.pallet_payload(),
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_auditor_cannot_load_pallet(self):
        self.client.force_authenticate(user=self.auditor)

        response = self.client.post(
            "/api/pallets/",
            self.pallet_payload(),
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_pallet_cannot_be_loaded_into_transfer_point(self):
        self.client.force_authenticate(user=self.technician)

        response = self.client.post(
            "/api/pallets/",
            self.pallet_payload(location=self.transfer.id),
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_storage_location_cannot_hold_two_active_pallets(self):
        self.client.force_authenticate(user=self.technician)

        first_response = self.client.post(
            "/api/pallets/",
            self.pallet_payload("PAL-TEST-001"),
            format="json",
        )

        second_response = self.client.post(
            "/api/pallets/",
            self.pallet_payload("PAL-TEST-002"),
            format="json",
        )

        self.assertEqual(first_response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(second_response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_technician_can_unload_pallet_and_preserve_history(self):
        pallet = Pallet.objects.create(
            pallet_number="PAL-UNLOAD-001",
            barcode="BC-UNLOAD-001",
            product_name="Test Keyboard",
            quantity=5,
            location=self.location_b1,
            status=Pallet.Status.IN_STOCK,
            created_by=self.technician,
        )

        self.client.force_authenticate(user=self.technician)

        response = self.client.post(
            f"/api/pallets/{pallet.id}/unload/"
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)

        pallet.refresh_from_db()

        self.assertEqual(pallet.status, Pallet.Status.UNLOADED)
        self.assertIsNone(pallet.location)
        self.assertIsNotNone(pallet.unloaded_at)

        self.assertTrue(
            Pallet.objects.filter(
                pallet_number="PAL-UNLOAD-001"
            ).exists()
        )

    def test_auditor_cannot_unload_pallet(self):
        pallet = Pallet.objects.create(
            pallet_number="PAL-AUDIT-001",
            barcode="BC-AUDIT-001",
            product_name="Test Mouse",
            quantity=3,
            location=self.location_b1,
            status=Pallet.Status.IN_STOCK,
            created_by=self.technician,
        )

        self.client.force_authenticate(user=self.auditor)

        response = self.client.post(
            f"/api/pallets/{pallet.id}/unload/"
        )

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

        pallet.refresh_from_db()
        self.assertEqual(pallet.status, Pallet.Status.IN_STOCK)
