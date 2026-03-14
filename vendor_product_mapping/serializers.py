from rest_framework import serializers
from .models import VendorProductMapping
from vendor.models import Vendor
from product.models import Product


class VendorProductMappingSerializer(serializers.ModelSerializer):
    """Serializer for VendorProductMapping with comprehensive validation."""
    vendor_name = serializers.CharField(source='vendor.name', read_only=True)
    product_name = serializers.CharField(source='product.name', read_only=True)

    class Meta:
        model = VendorProductMapping
        fields = [
            'id', 'vendor', 'product', 'vendor_name', 'product_name',
            'primary_mapping', 'is_active', 'created_at', 'updated_at',
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']

    def validate_vendor(self, value):
        if not Vendor.objects.filter(pk=value.pk).exists():
            raise serializers.ValidationError("Vendor does not exist.")
        return value

    def validate_product(self, value):
        if not Product.objects.filter(pk=value.pk).exists():
            raise serializers.ValidationError("Product does not exist.")
        return value

    def validate(self, attrs):
        vendor = attrs.get('vendor', getattr(self.instance, 'vendor', None))
        product = attrs.get('product', getattr(self.instance, 'product', None))
        primary_mapping = attrs.get('primary_mapping', getattr(self.instance, 'primary_mapping', False))

        # Prevent duplicate vendor-product pair
        if vendor and product:
            qs = VendorProductMapping.objects.filter(vendor=vendor, product=product)
            if self.instance:
                qs = qs.exclude(pk=self.instance.pk)
            if qs.exists():
                raise serializers.ValidationError(
                    {"non_field_errors": ["This vendor-product mapping already exists."]}
                )

        # Only ONE primary_mapping=True per vendor
        if primary_mapping and vendor:
            qs = VendorProductMapping.objects.filter(vendor=vendor, primary_mapping=True)
            if self.instance:
                qs = qs.exclude(pk=self.instance.pk)
            if qs.exists():
                raise serializers.ValidationError(
                    {"primary_mapping": [f"Vendor '{vendor.name}' already has a primary product mapping."]}
                )

        return attrs
