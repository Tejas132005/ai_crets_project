from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework import status
from .models import Course
from product.models import Product
from product_course_mapping.models import ProductCourseMapping


class CourseAPITest(TestCase):
    """Test suite for Course API endpoints."""

    def setUp(self):
        self.client = APIClient()
        self.course = Course.objects.create(
            name="Python Basics", code="PY-101", description="Intro to Python"
        )

    # ───────────────── LIST ─────────────────
    def test_list_courses(self):
        """GET /api/courses/ should return all courses."""
        response = self.client.get("/api/courses/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    # ───────────────── CREATE ─────────────────
    def test_create_course_success(self):
        """POST /api/courses/ with valid data should create course."""
        data = {"name": "Django Web Dev", "code": "DJ-201", "description": "Django framework"}
        response = self.client.post("/api/courses/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["name"], "Django Web Dev")

    def test_create_course_duplicate_code(self):
        """POST /api/courses/ with existing code should return 400."""
        data = {"name": "Another Python", "code": "PY-101"}
        response = self.client.post("/api/courses/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_create_course_missing_fields(self):
        """POST /api/courses/ without required fields should return 400."""
        response = self.client.post("/api/courses/", {}, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    # ───────────────── RETRIEVE ─────────────────
    def test_get_course_success(self):
        """GET /api/courses/{id}/ should return the course."""
        response = self.client.get(f"/api/courses/{self.course.id}/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["code"], "PY-101")

    def test_get_course_not_found(self):
        """GET /api/courses/9999/ should return 404."""
        response = self.client.get("/api/courses/9999/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    # ───────────────── UPDATE ─────────────────
    def test_update_course_put(self):
        """PUT /api/courses/{id}/ should fully update."""
        data = {"name": "Python Advanced", "code": "PY-101", "description": "Advanced Python", "is_active": True}
        response = self.client.put(f"/api/courses/{self.course.id}/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["name"], "Python Advanced")

    def test_update_course_patch(self):
        """PATCH /api/courses/{id}/ should partially update."""
        response = self.client.patch(
            f"/api/courses/{self.course.id}/", {"name": "Python 3 Basics"}, format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["name"], "Python 3 Basics")

    # ───────────────── DELETE ─────────────────
    def test_delete_course_success(self):
        """DELETE /api/courses/{id}/ should delete the course."""
        response = self.client.delete(f"/api/courses/{self.course.id}/")
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)

    # ───────────────── FILTERING ─────────────────
    def test_filter_courses_by_product_id(self):
        """GET /api/courses/?product_id=X should return only mapped courses."""
        product = Product.objects.create(name="TestProduct", code="TP-001")
        ProductCourseMapping.objects.create(product=product, course=self.course, is_active=True)

        response = self.client.get(f"/api/courses/?product_id={product.id}")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]["code"], "PY-101")

    def test_filter_courses_by_invalid_product_id(self):
        """GET /api/courses/?product_id=9999 should return empty list."""
        response = self.client.get("/api/courses/?product_id=9999")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 0)
