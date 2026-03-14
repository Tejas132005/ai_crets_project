from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework import status
from .models import Product
from vendor.models import Vendor
from vendor_product_mapping.models import VendorProductMapping


class ProductAPITest(TestCase):
    """Test suite for Product API endpoints."""

    def setUp(self):
        self.client = APIClient()
        self.product = Product.objects.create(
            name="Azure Cloud", code="AZ-900", description="Cloud platform"
        )

    # ───────────────── LIST ─────────────────
    def test_list_products(self):
        """GET /api/products/ should return all products."""
        response = self.client.get("/api/products/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    # ───────────────── CREATE ─────────────────
    def test_create_product_success(self):
        """POST /api/products/ with valid data should create product."""
        data = {"name": "AWS", "code": "AWS-001", "description": "Amazon cloud"}
        response = self.client.post("/api/products/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["name"], "AWS")

    def test_create_product_duplicate_code(self):
        """POST /api/products/ with existing code should return 400."""
        data = {"name": "Azure Again", "code": "AZ-900"}
        response = self.client.post("/api/products/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_create_product_missing_fields(self):
        """POST /api/products/ without required fields should return 400."""
        response = self.client.post("/api/products/", {}, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    # ───────────────── RETRIEVE ─────────────────
    def test_get_product_success(self):
        """GET /api/products/{id}/ should return the product."""
        response = self.client.get(f"/api/products/{self.product.id}/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["code"], "AZ-900")

    def test_get_product_not_found(self):
        """GET /api/products/9999/ should return 404."""
        response = self.client.get("/api/products/9999/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    # ───────────────── UPDATE ─────────────────
    def test_update_product_put(self):
        """PUT /api/products/{id}/ should fully update the product."""
        data = {"name": "Azure Cloud V2", "code": "AZ-900", "description": "Updated", "is_active": True}
        response = self.client.put(f"/api/products/{self.product.id}/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["name"], "Azure Cloud V2")

    def test_update_product_patch(self):
        """PATCH /api/products/{id}/ should partially update."""
        response = self.client.patch(
            f"/api/products/{self.product.id}/", {"description": "Patched"}, format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["description"], "Patched")

    # ───────────────── DELETE ─────────────────
    def test_delete_product_success(self):
        """DELETE /api/products/{id}/ should delete the product."""
        response = self.client.delete(f"/api/products/{self.product.id}/")
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)

    # ───────────────── FILTERING ─────────────────
    def test_filter_products_by_vendor_id(self):
        """GET /api/products/?vendor_id=X should return only mapped products."""
        vendor = Vendor.objects.create(name="TestVendor", code="TV-001")
        product2 = Product.objects.create(name="Unmapped Product", code="UP-001")
        VendorProductMapping.objects.create(vendor=vendor, product=self.product, is_active=True)

        response = self.client.get(f"/api/products/?vendor_id={vendor.id}")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]["code"], "AZ-900")

    def test_filter_products_by_invalid_vendor_id(self):
        """GET /api/products/?vendor_id=9999 should return empty list."""
        response = self.client.get("/api/products/?vendor_id=9999")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 0)
