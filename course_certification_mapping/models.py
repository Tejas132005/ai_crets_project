from django.db import models
from edtech_api.base_model import TimeStampedModel
from course.models import Course
from certification.models import Certification


class CourseCertificationMapping(TimeStampedModel):
    """Mapping model linking Course to Certification."""
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='certification_mappings')
    certification = models.ForeignKey(Certification, on_delete=models.CASCADE, related_name='course_mappings')
    primary_mapping = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = 'course_certification_mappings'
        unique_together = ('course', 'certification')
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.course.name} → {self.certification.name} (Primary: {self.primary_mapping})"
