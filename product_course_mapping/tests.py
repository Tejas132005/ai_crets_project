from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework import status
from product.models import Product
from course.models import Course
from .models import ProductCourseMapping


class ProductCourseMappingAPITest(TestCase):
    """Test suite for ProductCourseMapping API endpoints."""

    def setUp(self):
        self.client = APIClient()
        self.product = Product.objects.create(name="Azure Cloud", code="AZ-001")
        self.product2 = Product.objects.create(name="AWS Cloud", code="AWS-001")
        self.course = Course.objects.create(name="Cloud Fundamentals", code="CF-101")
        self.course2 = Course.objects.create(name="DevOps Essentials", code="DO-201")
        self.mapping = ProductCourseMapping.objects.create(
            product=self.product, course=self.course, primary_mapping=False
        )

    # ───────────────── LIST ─────────────────
    def test_list_mappings(self):
        """GET /api/product-course-mappings/ should return all mappings."""
        response = self.client.get("/api/product-course-mappings/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertIn("product_name", response.data[0])
        self.assertIn("course_name", response.data[0])

    # ───────────────── CREATE ─────────────────
    def test_create_mapping_success(self):
        """POST with valid data should create mapping."""
        data = {"product": self.product.id, "course": self.course2.id, "primary_mapping": False}
        response = self.client.post("/api/product-course-mappings/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_create_mapping_duplicate_pair(self):
        """POST with same product-course pair should return 400."""
        data = {"product": self.product.id, "course": self.course.id}
        response = self.client.post("/api/product-course-mappings/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_create_mapping_primary_conflict(self):
        """POST with primary_mapping=True when product already has primary should fail."""
        self.mapping.primary_mapping = True
        self.mapping.save()

        data = {"product": self.product.id, "course": self.course2.id, "primary_mapping": True}
        response = self.client.post("/api/product-course-mappings/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("primary_mapping", response.data)

    def test_create_mapping_primary_different_product(self):
        """POST with primary_mapping=True for DIFFERENT product should succeed."""
        self.mapping.primary_mapping = True
        self.mapping.save()

        data = {"product": self.product2.id, "course": self.course.id, "primary_mapping": True}
        response = self.client.post("/api/product-course-mappings/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_create_mapping_invalid_product(self):
        """POST with non-existent product ID should return 400."""
        data = {"product": 9999, "course": self.course.id}
        response = self.client.post("/api/product-course-mappings/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_create_mapping_invalid_course(self):
        """POST with non-existent course ID should return 400."""
        data = {"product": self.product.id, "course": 9999}
        response = self.client.post("/api/product-course-mappings/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    # ───────────────── RETRIEVE ─────────────────
    def test_get_mapping_success(self):
        """GET should return the mapping."""
        response = self.client.get(f"/api/product-course-mappings/{self.mapping.id}/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_get_mapping_not_found(self):
        """GET with invalid ID should return 404."""
        response = self.client.get("/api/product-course-mappings/9999/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    # ───────────────── UPDATE ─────────────────
    def test_update_mapping_patch(self):
        """PATCH should partially update."""
        response = self.client.patch(
            f"/api/product-course-mappings/{self.mapping.id}/",
            {"primary_mapping": True},
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["primary_mapping"], True)

    def test_update_mapping_put(self):
        """PUT should fully update."""
        data = {
            "product": self.product.id,
            "course": self.course.id,
            "primary_mapping": True,
            "is_active": False,
        }
        response = self.client.put(
            f"/api/product-course-mappings/{self.mapping.id}/", data, format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["is_active"], False)

    # ───────────────── DELETE ─────────────────
    def test_delete_mapping_success(self):
        """DELETE should remove the mapping."""
        response = self.client.delete(f"/api/product-course-mappings/{self.mapping.id}/")
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)

    def test_delete_mapping_not_found(self):
        """DELETE with invalid ID should return 404."""
        response = self.client.delete("/api/product-course-mappings/9999/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
