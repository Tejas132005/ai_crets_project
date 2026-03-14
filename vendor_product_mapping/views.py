from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from .models import VendorProductMapping
from .serializers import VendorProductMappingSerializer


class VendorProductMappingListCreateView(APIView):
    """
    GET  /api/vendor-product-mappings/  — List all mappings
    POST /api/vendor-product-mappings/  — Create a new mapping
    """

    @swagger_auto_schema(
        operation_description="Retrieve a list of all vendor-product mappings.",
        operation_summary="List Vendor-Product Mappings",
        tags=['Vendor-Product Mappings'],
        responses={200: VendorProductMappingSerializer(many=True)},
    )
    def get(self, request):
        mappings = VendorProductMapping.objects.select_related('vendor', 'product').all()
        serializer = VendorProductMappingSerializer(mappings, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @swagger_auto_schema(
        operation_description="Create a new vendor-product mapping. Only one primary mapping per vendor is allowed.",
        operation_summary="Create Vendor-Product Mapping",
        tags=['Vendor-Product Mappings'],
        request_body=VendorProductMappingSerializer,
        responses={
            201: VendorProductMappingSerializer,
            400: openapi.Response(description="Validation error"),
        },
    )
    def post(self, request):
        serializer = VendorProductMappingSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class VendorProductMappingDetailView(APIView):
    """
    GET    /api/vendor-product-mappings/{id}/  — Retrieve a mapping
    PUT    /api/vendor-product-mappings/{id}/  — Full update a mapping
    PATCH  /api/vendor-product-mappings/{id}/  — Partial update a mapping
    DELETE /api/vendor-product-mappings/{id}/  — Delete a mapping
    """

    def get_object(self, pk):
        try:
            return VendorProductMapping.objects.select_related('vendor', 'product').get(pk=pk)
        except VendorProductMapping.DoesNotExist:
            return None

    @swagger_auto_schema(
        operation_description="Retrieve a specific vendor-product mapping by ID.",
        operation_summary="Get Vendor-Product Mapping",
        tags=['Vendor-Product Mappings'],
        responses={
            200: VendorProductMappingSerializer,
            404: openapi.Response(description="Mapping not found"),
        },
    )
    def get(self, request, pk):
        mapping = self.get_object(pk)
        if mapping is None:
            return Response({"detail": "Vendor-Product mapping not found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = VendorProductMappingSerializer(mapping)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @swagger_auto_schema(
        operation_description="Fully update a vendor-product mapping by ID.",
        operation_summary="Update Vendor-Product Mapping",
        tags=['Vendor-Product Mappings'],
        request_body=VendorProductMappingSerializer,
        responses={
            200: VendorProductMappingSerializer,
            400: openapi.Response(description="Validation error"),
            404: openapi.Response(description="Mapping not found"),
        },
    )
    def put(self, request, pk):
        mapping = self.get_object(pk)
        if mapping is None:
            return Response({"detail": "Vendor-Product mapping not found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = VendorProductMappingSerializer(mapping, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_description="Partially update a vendor-product mapping by ID.",
        operation_summary="Partial Update Vendor-Product Mapping",
        tags=['Vendor-Product Mappings'],
        request_body=VendorProductMappingSerializer,
        responses={
            200: VendorProductMappingSerializer,
            400: openapi.Response(description="Validation error"),
            404: openapi.Response(description="Mapping not found"),
        },
    )
    def patch(self, request, pk):
        mapping = self.get_object(pk)
        if mapping is None:
            return Response({"detail": "Vendor-Product mapping not found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = VendorProductMappingSerializer(mapping, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_description="Delete a vendor-product mapping by ID.",
        operation_summary="Delete Vendor-Product Mapping",
        tags=['Vendor-Product Mappings'],
        responses={
            204: openapi.Response(description="Mapping deleted successfully"),
            404: openapi.Response(description="Mapping not found"),
        },
    )
    def delete(self, request, pk):
        mapping = self.get_object(pk)
        if mapping is None:
            return Response({"detail": "Vendor-Product mapping not found."}, status=status.HTTP_404_NOT_FOUND)
        mapping.delete()
        return Response({"detail": "Vendor-Product mapping deleted successfully."}, status=status.HTTP_204_NO_CONTENT)
