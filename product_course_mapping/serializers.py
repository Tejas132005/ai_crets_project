from rest_framework import serializers
from .models import ProductCourseMapping
from product.models import Product
from course.models import Course


class ProductCourseMappingSerializer(serializers.ModelSerializer):
    """Serializer for ProductCourseMapping with comprehensive validation."""
    product_name = serializers.CharField(source='product.name', read_only=True)
    course_name = serializers.CharField(source='course.name', read_only=True)

    class Meta:
        model = ProductCourseMapping
        fields = [
            'id', 'product', 'course', 'product_name', 'course_name',
            'primary_mapping', 'is_active', 'created_at', 'updated_at',
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']

    def validate_product(self, value):
        if not Product.objects.filter(pk=value.pk).exists():
            raise serializers.ValidationError("Product does not exist.")
        return value

    def validate_course(self, value):
        if not Course.objects.filter(pk=value.pk).exists():
            raise serializers.ValidationError("Course does not exist.")
        return value

    def validate(self, attrs):
        product = attrs.get('product', getattr(self.instance, 'product', None))
        course = attrs.get('course', getattr(self.instance, 'course', None))
        primary_mapping = attrs.get('primary_mapping', getattr(self.instance, 'primary_mapping', False))

        # Prevent duplicate product-course pair
        if product and course:
            qs = ProductCourseMapping.objects.filter(product=product, course=course)
            if self.instance:
                qs = qs.exclude(pk=self.instance.pk)
            if qs.exists():
                raise serializers.ValidationError(
                    {"non_field_errors": ["This product-course mapping already exists."]}
                )

        # Only ONE primary_mapping=True per product
        if primary_mapping and product:
            qs = ProductCourseMapping.objects.filter(product=product, primary_mapping=True)
            if self.instance:
                qs = qs.exclude(pk=self.instance.pk)
            if qs.exists():
                raise serializers.ValidationError(
                    {"primary_mapping": [f"Product '{product.name}' already has a primary course mapping."]}
                )

        return attrs
