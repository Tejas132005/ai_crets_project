from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from .models import CourseCertificationMapping
from .serializers import CourseCertificationMappingSerializer


class CourseCertificationMappingListCreateView(APIView):
    """
    GET  /api/course-certification-mappings/  — List all mappings
    POST /api/course-certification-mappings/  — Create a new mapping
    """

    @swagger_auto_schema(
        operation_description="Retrieve a list of all course-certification mappings.",
        operation_summary="List Course-Certification Mappings",
        tags=['Course-Certification Mappings'],
        responses={200: CourseCertificationMappingSerializer(many=True)},
    )
    def get(self, request):
        mappings = CourseCertificationMapping.objects.select_related('course', 'certification').all()
        serializer = CourseCertificationMappingSerializer(mappings, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @swagger_auto_schema(
        operation_description="Create a new course-certification mapping. Only one primary mapping per course is allowed.",
        operation_summary="Create Course-Certification Mapping",
        tags=['Course-Certification Mappings'],
        request_body=CourseCertificationMappingSerializer,
        responses={
            201: CourseCertificationMappingSerializer,
            400: openapi.Response(description="Validation error"),
        },
    )
    def post(self, request):
        serializer = CourseCertificationMappingSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CourseCertificationMappingDetailView(APIView):
    """
    GET    /api/course-certification-mappings/{id}/  — Retrieve a mapping
    PUT    /api/course-certification-mappings/{id}/  — Full update a mapping
    PATCH  /api/course-certification-mappings/{id}/  — Partial update a mapping
    DELETE /api/course-certification-mappings/{id}/  — Delete a mapping
    """

    def get_object(self, pk):
        try:
            return CourseCertificationMapping.objects.select_related('course', 'certification').get(pk=pk)
        except CourseCertificationMapping.DoesNotExist:
            return None

    @swagger_auto_schema(
        operation_description="Retrieve a specific course-certification mapping by ID.",
        operation_summary="Get Course-Certification Mapping",
        tags=['Course-Certification Mappings'],
        responses={
            200: CourseCertificationMappingSerializer,
            404: openapi.Response(description="Mapping not found"),
        },
    )
    def get(self, request, pk):
        mapping = self.get_object(pk)
        if mapping is None:
            return Response({"detail": "Course-Certification mapping not found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = CourseCertificationMappingSerializer(mapping)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @swagger_auto_schema(
        operation_description="Fully update a course-certification mapping by ID.",
        operation_summary="Update Course-Certification Mapping",
        tags=['Course-Certification Mappings'],
        request_body=CourseCertificationMappingSerializer,
        responses={
            200: CourseCertificationMappingSerializer,
            400: openapi.Response(description="Validation error"),
            404: openapi.Response(description="Mapping not found"),
        },
    )
    def put(self, request, pk):
        mapping = self.get_object(pk)
        if mapping is None:
            return Response({"detail": "Course-Certification mapping not found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = CourseCertificationMappingSerializer(mapping, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_description="Partially update a course-certification mapping by ID.",
        operation_summary="Partial Update Course-Certification Mapping",
        tags=['Course-Certification Mappings'],
        request_body=CourseCertificationMappingSerializer,
        responses={
            200: CourseCertificationMappingSerializer,
            400: openapi.Response(description="Validation error"),
            404: openapi.Response(description="Mapping not found"),
        },
    )
    def patch(self, request, pk):
        mapping = self.get_object(pk)
        if mapping is None:
            return Response({"detail": "Course-Certification mapping not found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = CourseCertificationMappingSerializer(mapping, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_description="Delete a course-certification mapping by ID.",
        operation_summary="Delete Course-Certification Mapping",
        tags=['Course-Certification Mappings'],
        responses={
            204: openapi.Response(description="Mapping deleted successfully"),
            404: openapi.Response(description="Mapping not found"),
        },
    )
    def delete(self, request, pk):
        mapping = self.get_object(pk)
        if mapping is None:
            return Response({"detail": "Course-Certification mapping not found."}, status=status.HTTP_404_NOT_FOUND)
        mapping.delete()
        return Response({"detail": "Course-Certification mapping deleted successfully."}, status=status.HTTP_204_NO_CONTENT)
