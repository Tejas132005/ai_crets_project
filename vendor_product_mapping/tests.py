from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework import status
from vendor.models import Vendor
from product.models import Product
from .models import VendorProductMapping


class VendorProductMappingAPITest(TestCase):
    """Test suite for VendorProductMapping API endpoints."""

    def setUp(self):
        self.client = APIClient()
        self.vendor = Vendor.objects.create(name="Microsoft", code="MSFT")
        self.vendor2 = Vendor.objects.create(name="Google", code="GOOG")
        self.product = Product.objects.create(name="Azure", code="AZ-001")
        self.product2 = Product.objects.create(name="Office 365", code="O365")
        self.mapping = VendorProductMapping.objects.create(
            vendor=self.vendor, product=self.product, primary_mapping=False
        )

    # ───────────────── LIST ─────────────────
    def test_list_mappings(self):
        """GET /api/vendor-product-mappings/ should return all mappings."""
        response = self.client.get("/api/vendor-product-mappings/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        # Check nested names are included
        self.assertIn("vendor_name", response.data[0])
        self.assertIn("product_name", response.data[0])

    # ───────────────── CREATE ─────────────────
    def test_create_mapping_success(self):
        """POST with valid data should create mapping."""
        data = {"vendor": self.vendor.id, "product": self.product2.id, "primary_mapping": False}
        response = self.client.post("/api/vendor-product-mappings/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_create_mapping_duplicate_pair(self):
        """POST with same vendor-product pair should return 400."""
        data = {"vendor": self.vendor.id, "product": self.product.id, "primary_mapping": False}
        response = self.client.post("/api/vendor-product-mappings/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_create_mapping_primary_conflict(self):
        """POST with primary_mapping=True when vendor already has primary should fail."""
        # First, make the existing mapping primary
        self.mapping.primary_mapping = True
        self.mapping.save()

        # Try to create another primary mapping for the same vendor
        data = {"vendor": self.vendor.id, "product": self.product2.id, "primary_mapping": True}
        response = self.client.post("/api/vendor-product-mappings/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("primary_mapping", response.data)

    def test_create_mapping_primary_different_vendor(self):
        """POST with primary_mapping=True for a DIFFERENT vendor should succeed."""
        self.mapping.primary_mapping = True
        self.mapping.save()

        data = {"vendor": self.vendor2.id, "product": self.product.id, "primary_mapping": True}
        response = self.client.post("/api/vendor-product-mappings/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_create_mapping_invalid_vendor(self):
        """POST with non-existent vendor ID should return 400."""
        data = {"vendor": 9999, "product": self.product.id, "primary_mapping": False}
        response = self.client.post("/api/vendor-product-mappings/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_create_mapping_invalid_product(self):
        """POST with non-existent product ID should return 400."""
        data = {"vendor": self.vendor.id, "product": 9999, "primary_mapping": False}
        response = self.client.post("/api/vendor-product-mappings/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    # ───────────────── RETRIEVE ─────────────────
    def test_get_mapping_success(self):
        """GET /api/vendor-product-mappings/{id}/ should return the mapping."""
        response = self.client.get(f"/api/vendor-product-mappings/{self.mapping.id}/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["vendor"], self.vendor.id)

    def test_get_mapping_not_found(self):
        """GET /api/vendor-product-mappings/9999/ should return 404."""
        response = self.client.get("/api/vendor-product-mappings/9999/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    # ───────────────── UPDATE ─────────────────
    def test_update_mapping_patch(self):
        """PATCH should partially update mapping."""
        response = self.client.patch(
            f"/api/vendor-product-mappings/{self.mapping.id}/",
            {"is_active": False},
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["is_active"], False)

    def test_update_mapping_put(self):
        """PUT should fully update mapping."""
        data = {
            "vendor": self.vendor.id,
            "product": self.product.id,
            "primary_mapping": True,
            "is_active": True,
        }
        response = self.client.put(
            f"/api/vendor-product-mappings/{self.mapping.id}/", data, format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["primary_mapping"], True)

    # ───────────────── DELETE ─────────────────
    def test_delete_mapping_success(self):
        """DELETE should remove the mapping."""
        response = self.client.delete(f"/api/vendor-product-mappings/{self.mapping.id}/")
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(VendorProductMapping.objects.filter(id=self.mapping.id).exists())

    def test_delete_mapping_not_found(self):
        """DELETE /api/vendor-product-mappings/9999/ should return 404."""
        response = self.client.delete("/api/vendor-product-mappings/9999/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
