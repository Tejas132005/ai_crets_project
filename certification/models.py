from django.db import models
from edtech_api.base_model import TimeStampedModel


class Certification(TimeStampedModel):
    """Master model representing a Certification entity."""
    name = models.CharField(max_length=255)
    code = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True, default='')
    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = 'certifications'
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} ({self.code})"
