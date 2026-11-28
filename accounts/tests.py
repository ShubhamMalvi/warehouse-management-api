
from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase
from rest_framework import status

User = get_user_model()


class AuthenticationAndPermissionTests(APITestCase):

    def setUp(self):
        self.admin = User.objects.create_user(
            username="testadmin",
            email="admin@test.com",
            password="TestAdmin@12345",
            role="ADMIN",
        )

        self.auditor = User.objects.create_user(
            username="testauditor",
            email="auditor@test.com",
            password="TestAuditor@12345",
            role="AUDITOR",
        )

        self.technician = User.objects.create_user(
            username="testtechnician",
            email="technician@test.com",
            password="TestTechnician@12345",
            role="TECHNICIAN",
        )

    def test_user_can_login(self):
        response = self.client.post(
            "/api/auth/login/",
            {
                "username": "testadmin",
                "password": "TestAdmin@12345",
            },
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("access", response.data)
        self.assertIn("refresh", response.data)
        self.assertEqual(response.data["user"]["role"], "ADMIN")

    def test_admin_can_list_users(self):
        self.client.force_authenticate(user=self.admin)

        response = self.client.get("/api/auth/users/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_auditor_cannot_manage_users(self):
        self.client.force_authenticate(user=self.auditor)

        response = self.client.get("/api/auth/users/")

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_technician_cannot_manage_users(self):
        self.client.force_authenticate(user=self.technician)

        response = self.client.get("/api/auth/users/")

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_unauthenticated_user_cannot_access_users(self):
        response = self.client.get("/api/auth/users/")

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
