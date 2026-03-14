from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework import status
from .models import Vendor


class VendorAPITest(TestCase):
    """Test suite for Vendor API endpoints."""

    def setUp(self):
        self.client = APIClient()
        self.vendor_data = {
            "name": "Microsoft",
            "code": "MSFT",
            "description": "Technology company",
            "is_active": True,
        }
        self.vendor = Vendor.objects.create(
            name="Google", code="GOOG", description="Search engine company"
        )

    # ───────────────── LIST ─────────────────
    def test_list_vendors(self):
        """GET /api/vendors/ should return all vendors."""
        response = self.client.get("/api/vendors/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    # ───────────────── CREATE ─────────────────
    def test_create_vendor_success(self):
        """POST /api/vendors/ with valid data should create vendor."""
        response = self.client.post("/api/vendors/", self.vendor_data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["name"], "Microsoft")
        self.assertEqual(response.data["code"], "MSFT")
        self.assertIn("id", response.data)
        self.assertIn("created_at", response.data)

    def test_create_vendor_missing_name(self):
        """POST /api/vendors/ without name should return 400."""
        data = {"code": "TEST"}
        response = self.client.post("/api/vendors/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_create_vendor_missing_code(self):
        """POST /api/vendors/ without code should return 400."""
        data = {"name": "Test Vendor"}
        response = self.client.post("/api/vendors/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_create_vendor_duplicate_code(self):
        """POST /api/vendors/ with existing code should return 400."""
        data = {"name": "Another Google", "code": "GOOG"}
        response = self.client.post("/api/vendors/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("code", response.data)

    # ───────────────── RETRIEVE ─────────────────
    def test_get_vendor_success(self):
        """GET /api/vendors/{id}/ should return the vendor."""
        response = self.client.get(f"/api/vendors/{self.vendor.id}/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["name"], "Google")

    def test_get_vendor_not_found(self):
        """GET /api/vendors/9999/ should return 404."""
        response = self.client.get("/api/vendors/9999/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    # ───────────────── UPDATE (PUT) ─────────────────
    def test_update_vendor_put(self):
        """PUT /api/vendors/{id}/ should fully update the vendor."""
        data = {"name": "Google LLC", "code": "GOOG", "description": "Updated", "is_active": False}
        response = self.client.put(f"/api/vendors/{self.vendor.id}/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["name"], "Google LLC")
        self.assertEqual(response.data["is_active"], False)

    def test_update_vendor_put_not_found(self):
        """PUT /api/vendors/9999/ should return 404."""
        data = {"name": "X", "code": "X"}
        response = self.client.put("/api/vendors/9999/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    # ───────────────── UPDATE (PATCH) ─────────────────
    def test_update_vendor_patch(self):
        """PATCH /api/vendors/{id}/ should partially update the vendor."""
        response = self.client.patch(
            f"/api/vendors/{self.vendor.id}/", {"name": "Alphabet"}, format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["name"], "Alphabet")
        self.assertEqual(response.data["code"], "GOOG")  # unchanged

    # ───────────────── DELETE ─────────────────
    def test_delete_vendor_success(self):
        """DELETE /api/vendors/{id}/ should delete the vendor."""
        response = self.client.delete(f"/api/vendors/{self.vendor.id}/")
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Vendor.objects.filter(id=self.vendor.id).exists())

    def test_delete_vendor_not_found(self):
        """DELETE /api/vendors/9999/ should return 404."""
        response = self.client.delete("/api/vendors/9999/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
