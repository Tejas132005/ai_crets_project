from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework import status
from course.models import Course
from certification.models import Certification
from .models import CourseCertificationMapping


class CourseCertificationMappingAPITest(TestCase):
    """Test suite for CourseCertificationMapping API endpoints."""

    def setUp(self):
        self.client = APIClient()
        self.course = Course.objects.create(name="Python Basics", code="PY-101")
        self.course2 = Course.objects.create(name="Django Advanced", code="DJ-301")
        self.cert = Certification.objects.create(name="PCEP", code="PCEP-30")
        self.cert2 = Certification.objects.create(name="PCAP", code="PCAP-31")
        self.mapping = CourseCertificationMapping.objects.create(
            course=self.course, certification=self.cert, primary_mapping=False
        )

    # ───────────────── LIST ─────────────────
    def test_list_mappings(self):
        """GET /api/course-certification-mappings/ should return all mappings."""
        response = self.client.get("/api/course-certification-mappings/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertIn("course_name", response.data[0])
        self.assertIn("certification_name", response.data[0])

    # ───────────────── CREATE ─────────────────
    def test_create_mapping_success(self):
        """POST with valid data should create mapping."""
        data = {"course": self.course.id, "certification": self.cert2.id, "primary_mapping": False}
        response = self.client.post("/api/course-certification-mappings/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_create_mapping_duplicate_pair(self):
        """POST with same course-certification pair should return 400."""
        data = {"course": self.course.id, "certification": self.cert.id}
        response = self.client.post("/api/course-certification-mappings/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_create_mapping_primary_conflict(self):
        """POST with primary_mapping=True when course already has primary should fail."""
        self.mapping.primary_mapping = True
        self.mapping.save()

        data = {"course": self.course.id, "certification": self.cert2.id, "primary_mapping": True}
        response = self.client.post("/api/course-certification-mappings/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("primary_mapping", response.data)

    def test_create_mapping_primary_different_course(self):
        """POST with primary_mapping=True for DIFFERENT course should succeed."""
        self.mapping.primary_mapping = True
        self.mapping.save()

        data = {"course": self.course2.id, "certification": self.cert.id, "primary_mapping": True}
        response = self.client.post("/api/course-certification-mappings/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_create_mapping_invalid_course(self):
        """POST with non-existent course ID should return 400."""
        data = {"course": 9999, "certification": self.cert.id}
        response = self.client.post("/api/course-certification-mappings/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_create_mapping_invalid_certification(self):
        """POST with non-existent certification ID should return 400."""
        data = {"course": self.course.id, "certification": 9999}
        response = self.client.post("/api/course-certification-mappings/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    # ───────────────── RETRIEVE ─────────────────
    def test_get_mapping_success(self):
        """GET should return the mapping."""
        response = self.client.get(f"/api/course-certification-mappings/{self.mapping.id}/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_get_mapping_not_found(self):
        """GET with invalid ID should return 404."""
        response = self.client.get("/api/course-certification-mappings/9999/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    # ───────────────── UPDATE ─────────────────
    def test_update_mapping_patch(self):
        """PATCH should partially update."""
        response = self.client.patch(
            f"/api/course-certification-mappings/{self.mapping.id}/",
            {"primary_mapping": True},
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["primary_mapping"], True)

    def test_update_mapping_put(self):
        """PUT should fully update."""
        data = {
            "course": self.course.id,
            "certification": self.cert.id,
            "primary_mapping": True,
            "is_active": False,
        }
        response = self.client.put(
            f"/api/course-certification-mappings/{self.mapping.id}/", data, format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["is_active"], False)

    # ───────────────── DELETE ─────────────────
    def test_delete_mapping_success(self):
        """DELETE should remove the mapping."""
        response = self.client.delete(f"/api/course-certification-mappings/{self.mapping.id}/")
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)

    def test_delete_mapping_not_found(self):
        """DELETE with invalid ID should return 404."""
        response = self.client.delete("/api/course-certification-mappings/9999/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
