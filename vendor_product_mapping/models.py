from django.db import models
from edtech_api.base_model import TimeStampedModel
from vendor.models import Vendor
from product.models import Product


class VendorProductMapping(TimeStampedModel):
    """Mapping model linking Vendor to Product."""
    vendor = models.ForeignKey(Vendor, on_delete=models.CASCADE, related_name='product_mappings')
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='vendor_mappings')
    primary_mapping = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = 'vendor_product_mappings'
        unique_together = ('vendor', 'product')
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.vendor.name} → {self.product.name} (Primary: {self.primary_mapping})"
