from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework import status
from .models import Certification
from course.models import Course
from course_certification_mapping.models import CourseCertificationMapping


class CertificationAPITest(TestCase):
    """Test suite for Certification API endpoints."""

    def setUp(self):
        self.client = APIClient()
        self.cert = Certification.objects.create(
            name="AWS Solutions Architect", code="AWS-SAA", description="AWS certification"
        )

    # ───────────────── LIST ─────────────────
    def test_list_certifications(self):
        """GET /api/certifications/ should return all certifications."""
        response = self.client.get("/api/certifications/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    # ───────────────── CREATE ─────────────────
    def test_create_certification_success(self):
        """POST /api/certifications/ with valid data should create certification."""
        data = {"name": "GCP Professional", "code": "GCP-PCA", "description": "Google Cloud cert"}
        response = self.client.post("/api/certifications/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["name"], "GCP Professional")
        self.assertIn("id", response.data)
        self.assertIn("created_at", response.data)
        self.assertIn("updated_at", response.data)

    def test_create_certification_duplicate_code(self):
        """POST /api/certifications/ with existing code should return 400."""
        data = {"name": "Duplicate", "code": "AWS-SAA"}
        response = self.client.post("/api/certifications/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_create_certification_missing_name(self):
        """POST /api/certifications/ without name should return 400."""
        data = {"code": "TEST-001"}
        response = self.client.post("/api/certifications/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_create_certification_missing_code(self):
        """POST /api/certifications/ without code should return 400."""
        data = {"name": "Test Cert"}
        response = self.client.post("/api/certifications/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    # ───────────────── RETRIEVE ─────────────────
    def test_get_certification_success(self):
        """GET /api/certifications/{id}/ should return the certification."""
        response = self.client.get(f"/api/certifications/{self.cert.id}/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["code"], "AWS-SAA")
        self.assertEqual(response.data["name"], "AWS Solutions Architect")

    def test_get_certification_not_found(self):
        """GET /api/certifications/9999/ should return 404."""
        response = self.client.get("/api/certifications/9999/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    # ───────────────── UPDATE ─────────────────
    def test_update_certification_put(self):
        """PUT /api/certifications/{id}/ should fully update."""
        data = {
            "name": "AWS SA Professional",
            "code": "AWS-SAP",
            "description": "Professional level",
            "is_active": True,
        }
        response = self.client.put(f"/api/certifications/{self.cert.id}/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["name"], "AWS SA Professional")
        self.assertEqual(response.data["code"], "AWS-SAP")

    def test_update_certification_patch(self):
        """PATCH /api/certifications/{id}/ should partially update."""
        response = self.client.patch(
            f"/api/certifications/{self.cert.id}/",
            {"description": "Patched description"},
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["description"], "Patched description")
        self.assertEqual(response.data["code"], "AWS-SAA")  # unchanged

    def test_update_certification_not_found(self):
        """PUT /api/certifications/9999/ should return 404."""
        data = {"name": "X", "code": "X"}
        response = self.client.put("/api/certifications/9999/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    # ───────────────── DELETE ─────────────────
    def test_delete_certification_success(self):
        """DELETE /api/certifications/{id}/ should delete."""
        response = self.client.delete(f"/api/certifications/{self.cert.id}/")
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Certification.objects.filter(id=self.cert.id).exists())

    def test_delete_certification_not_found(self):
        """DELETE /api/certifications/9999/ should return 404."""
        response = self.client.delete("/api/certifications/9999/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    # ───────────────── FILTERING ─────────────────
    def test_filter_certifications_by_course_id(self):
        """GET /api/certifications/?course_id=X should return only mapped certs."""
        course = Course.objects.create(name="TestCourse", code="TC-001")
        CourseCertificationMapping.objects.create(
            course=course, certification=self.cert, is_active=True
        )

        response = self.client.get(f"/api/certifications/?course_id={course.id}")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]["code"], "AWS-SAA")

    def test_filter_certifications_by_invalid_course_id(self):
        """GET /api/certifications/?course_id=9999 should return empty list."""
        response = self.client.get("/api/certifications/?course_id=9999")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 0)
