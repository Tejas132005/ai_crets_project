from django.db import models
from edtech_api.base_model import TimeStampedModel
from product.models import Product
from course.models import Course


class ProductCourseMapping(TimeStampedModel):
    """Mapping model linking Product to Course."""
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='course_mappings')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='product_mappings')
    primary_mapping = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = 'product_course_mappings'
        unique_together = ('product', 'course')
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.product.name} → {self.course.name} (Primary: {self.primary_mapping})"
