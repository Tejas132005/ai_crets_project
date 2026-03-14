from rest_framework import serializers
from .models import CourseCertificationMapping
from course.models import Course
from certification.models import Certification


class CourseCertificationMappingSerializer(serializers.ModelSerializer):
    """Serializer for CourseCertificationMapping with comprehensive validation."""
    course_name = serializers.CharField(source='course.name', read_only=True)
    certification_name = serializers.CharField(source='certification.name', read_only=True)

    class Meta:
        model = CourseCertificationMapping
        fields = [
            'id', 'course', 'certification', 'course_name', 'certification_name',
            'primary_mapping', 'is_active', 'created_at', 'updated_at',
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']

    def validate_course(self, value):
        if not Course.objects.filter(pk=value.pk).exists():
            raise serializers.ValidationError("Course does not exist.")
        return value

    def validate_certification(self, value):
        if not Certification.objects.filter(pk=value.pk).exists():
            raise serializers.ValidationError("Certification does not exist.")
        return value

    def validate(self, attrs):
        course = attrs.get('course', getattr(self.instance, 'course', None))
        certification = attrs.get('certification', getattr(self.instance, 'certification', None))
        primary_mapping = attrs.get('primary_mapping', getattr(self.instance, 'primary_mapping', False))

        # Prevent duplicate course-certification pair
        if course and certification:
            qs = CourseCertificationMapping.objects.filter(course=course, certification=certification)
            if self.instance:
                qs = qs.exclude(pk=self.instance.pk)
            if qs.exists():
                raise serializers.ValidationError(
                    {"non_field_errors": ["This course-certification mapping already exists."]}
                )

        # Only ONE primary_mapping=True per course
        if primary_mapping and course:
            qs = CourseCertificationMapping.objects.filter(course=course, primary_mapping=True)
            if self.instance:
                qs = qs.exclude(pk=self.instance.pk)
            if qs.exists():
                raise serializers.ValidationError(
                    {"primary_mapping": [f"Course '{course.name}' already has a primary certification mapping."]}
                )

        return attrs
