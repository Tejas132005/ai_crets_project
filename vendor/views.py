from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from .models import Vendor
from .serializers import VendorSerializer


class VendorListCreateView(APIView):
    """
    GET  /api/vendors/  — List all vendors
    POST /api/vendors/  — Create a new vendor
    """

    @swagger_auto_schema(
        operation_description="Retrieve a list of all vendors.",
        operation_summary="List Vendors",
        tags=['Vendors'],
        responses={200: VendorSerializer(many=True)},
    )
    def get(self, request):
        vendors = Vendor.objects.all()
        serializer = VendorSerializer(vendors, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @swagger_auto_schema(
        operation_description="Create a new vendor.",
        operation_summary="Create Vendor",
        tags=['Vendors'],
        request_body=VendorSerializer,
        responses={
            201: VendorSerializer,
            400: openapi.Response(description="Validation error"),
        },
    )
    def post(self, request):
        serializer = VendorSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class VendorDetailView(APIView):
    """
    GET    /api/vendors/{id}/  — Retrieve a vendor
    PUT    /api/vendors/{id}/  — Full update a vendor
    PATCH  /api/vendors/{id}/  — Partial update a vendor
    DELETE /api/vendors/{id}/  — Delete a vendor
    """

    def get_object(self, pk):
        try:
            return Vendor.objects.get(pk=pk)
        except Vendor.DoesNotExist:
            return None

    @swagger_auto_schema(
        operation_description="Retrieve a specific vendor by ID.",
        operation_summary="Get Vendor",
        tags=['Vendors'],
        responses={
            200: VendorSerializer,
            404: openapi.Response(description="Vendor not found"),
        },
    )
    def get(self, request, pk):
        vendor = self.get_object(pk)
        if vendor is None:
            return Response({"detail": "Vendor not found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = VendorSerializer(vendor)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @swagger_auto_schema(
        operation_description="Fully update a vendor by ID.",
        operation_summary="Update Vendor",
        tags=['Vendors'],
        request_body=VendorSerializer,
        responses={
            200: VendorSerializer,
            400: openapi.Response(description="Validation error"),
            404: openapi.Response(description="Vendor not found"),
        },
    )
    def put(self, request, pk):
        vendor = self.get_object(pk)
        if vendor is None:
            return Response({"detail": "Vendor not found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = VendorSerializer(vendor, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_description="Partially update a vendor by ID.",
        operation_summary="Partial Update Vendor",
        tags=['Vendors'],
        request_body=VendorSerializer,
        responses={
            200: VendorSerializer,
            400: openapi.Response(description="Validation error"),
            404: openapi.Response(description="Vendor not found"),
        },
    )
    def patch(self, request, pk):
        vendor = self.get_object(pk)
        if vendor is None:
            return Response({"detail": "Vendor not found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = VendorSerializer(vendor, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_description="Delete a vendor by ID.",
        operation_summary="Delete Vendor",
        tags=['Vendors'],
        responses={
            204: openapi.Response(description="Vendor deleted successfully"),
            404: openapi.Response(description="Vendor not found"),
        },
    )
    def delete(self, request, pk):
        vendor = self.get_object(pk)
        if vendor is None:
            return Response({"detail": "Vendor not found."}, status=status.HTTP_404_NOT_FOUND)
        vendor.delete()
        return Response({"detail": "Vendor deleted successfully."}, status=status.HTTP_204_NO_CONTENT)
