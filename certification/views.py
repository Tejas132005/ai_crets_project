from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from .models import Certification
from .serializers import CertificationSerializer


course_id_param = openapi.Parameter(
    'course_id', openapi.IN_QUERY,
    description="Filter certifications by course ID (via CourseCertificationMapping).",
    type=openapi.TYPE_INTEGER,
    required=False,
)


class CertificationListCreateView(APIView):
    """
    GET  /api/certifications/  — List all certifications (optionally filter by course_id)
    POST /api/certifications/  — Create a new certification
    """

    @swagger_auto_schema(
        operation_description="Retrieve a list of all certifications. Optionally filter by course_id via mapping.",
        operation_summary="List Certifications",
        tags=['Certifications'],
        manual_parameters=[course_id_param],
        responses={200: CertificationSerializer(many=True)},
    )
    def get(self, request):
        course_id = request.query_params.get('course_id')
        certifications = Certification.objects.all()
        if course_id:
            from course_certification_mapping.models import CourseCertificationMapping
            cert_ids = CourseCertificationMapping.objects.filter(
                course_id=course_id, is_active=True
            ).values_list('certification_id', flat=True)
            certifications = certifications.filter(id__in=cert_ids)
        serializer = CertificationSerializer(certifications, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @swagger_auto_schema(
        operation_description="Create a new certification.",
        operation_summary="Create Certification",
        tags=['Certifications'],
        request_body=CertificationSerializer,
        responses={
            201: CertificationSerializer,
            400: openapi.Response(description="Validation error"),
        },
    )
    def post(self, request):
        serializer = CertificationSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CertificationDetailView(APIView):
    """
    GET    /api/certifications/{id}/  — Retrieve a certification
    PUT    /api/certifications/{id}/  — Full update a certification
    PATCH  /api/certifications/{id}/  — Partial update a certification
    DELETE /api/certifications/{id}/  — Delete a certification
    """

    def get_object(self, pk):
        try:
            return Certification.objects.get(pk=pk)
        except Certification.DoesNotExist:
            return None

    @swagger_auto_schema(
        operation_description="Retrieve a specific certification by ID.",
        operation_summary="Get Certification",
        tags=['Certifications'],
        responses={
            200: CertificationSerializer,
            404: openapi.Response(description="Certification not found"),
        },
    )
    def get(self, request, pk):
        cert = self.get_object(pk)
        if cert is None:
            return Response({"detail": "Certification not found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = CertificationSerializer(cert)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @swagger_auto_schema(
        operation_description="Fully update a certification by ID.",
        operation_summary="Update Certification",
        tags=['Certifications'],
        request_body=CertificationSerializer,
        responses={
            200: CertificationSerializer,
            400: openapi.Response(description="Validation error"),
            404: openapi.Response(description="Certification not found"),
        },
    )
    def put(self, request, pk):
        cert = self.get_object(pk)
        if cert is None:
            return Response({"detail": "Certification not found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = CertificationSerializer(cert, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_description="Partially update a certification by ID.",
        operation_summary="Partial Update Certification",
        tags=['Certifications'],
        request_body=CertificationSerializer,
        responses={
            200: CertificationSerializer,
            400: openapi.Response(description="Validation error"),
            404: openapi.Response(description="Certification not found"),
        },
    )
    def patch(self, request, pk):
        cert = self.get_object(pk)
        if cert is None:
            return Response({"detail": "Certification not found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = CertificationSerializer(cert, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_description="Delete a certification by ID.",
        operation_summary="Delete Certification",
        tags=['Certifications'],
        responses={
            204: openapi.Response(description="Certification deleted successfully"),
            404: openapi.Response(description="Certification not found"),
        },
    )
    def delete(self, request, pk):
        cert = self.get_object(pk)
        if cert is None:
            return Response({"detail": "Certification not found."}, status=status.HTTP_404_NOT_FOUND)
        cert.delete()
        return Response({"detail": "Certification deleted successfully."}, status=status.HTTP_204_NO_CONTENT)
