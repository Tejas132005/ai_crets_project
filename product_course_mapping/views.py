from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from .models import ProductCourseMapping
from .serializers import ProductCourseMappingSerializer


class ProductCourseMappingListCreateView(APIView):
    """
    GET  /api/product-course-mappings/  — List all mappings
    POST /api/product-course-mappings/  — Create a new mapping
    """

    @swagger_auto_schema(
        operation_description="Retrieve a list of all product-course mappings.",
        operation_summary="List Product-Course Mappings",
        tags=['Product-Course Mappings'],
        responses={200: ProductCourseMappingSerializer(many=True)},
    )
    def get(self, request):
        mappings = ProductCourseMapping.objects.select_related('product', 'course').all()
        serializer = ProductCourseMappingSerializer(mappings, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @swagger_auto_schema(
        operation_description="Create a new product-course mapping. Only one primary mapping per product is allowed.",
        operation_summary="Create Product-Course Mapping",
        tags=['Product-Course Mappings'],
        request_body=ProductCourseMappingSerializer,
        responses={
            201: ProductCourseMappingSerializer,
            400: openapi.Response(description="Validation error"),
        },
    )
    def post(self, request):
        serializer = ProductCourseMappingSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ProductCourseMappingDetailView(APIView):
    """
    GET    /api/product-course-mappings/{id}/  — Retrieve a mapping
    PUT    /api/product-course-mappings/{id}/  — Full update a mapping
    PATCH  /api/product-course-mappings/{id}/  — Partial update a mapping
    DELETE /api/product-course-mappings/{id}/  — Delete a mapping
    """

    def get_object(self, pk):
        try:
            return ProductCourseMapping.objects.select_related('product', 'course').get(pk=pk)
        except ProductCourseMapping.DoesNotExist:
            return None

    @swagger_auto_schema(
        operation_description="Retrieve a specific product-course mapping by ID.",
        operation_summary="Get Product-Course Mapping",
        tags=['Product-Course Mappings'],
        responses={
            200: ProductCourseMappingSerializer,
            404: openapi.Response(description="Mapping not found"),
        },
    )
    def get(self, request, pk):
        mapping = self.get_object(pk)
        if mapping is None:
            return Response({"detail": "Product-Course mapping not found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = ProductCourseMappingSerializer(mapping)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @swagger_auto_schema(
        operation_description="Fully update a product-course mapping by ID.",
        operation_summary="Update Product-Course Mapping",
        tags=['Product-Course Mappings'],
        request_body=ProductCourseMappingSerializer,
        responses={
            200: ProductCourseMappingSerializer,
            400: openapi.Response(description="Validation error"),
            404: openapi.Response(description="Mapping not found"),
        },
    )
    def put(self, request, pk):
        mapping = self.get_object(pk)
        if mapping is None:
            return Response({"detail": "Product-Course mapping not found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = ProductCourseMappingSerializer(mapping, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_description="Partially update a product-course mapping by ID.",
        operation_summary="Partial Update Product-Course Mapping",
        tags=['Product-Course Mappings'],
        request_body=ProductCourseMappingSerializer,
        responses={
            200: ProductCourseMappingSerializer,
            400: openapi.Response(description="Validation error"),
            404: openapi.Response(description="Mapping not found"),
        },
    )
    def patch(self, request, pk):
        mapping = self.get_object(pk)
        if mapping is None:
            return Response({"detail": "Product-Course mapping not found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = ProductCourseMappingSerializer(mapping, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_description="Delete a product-course mapping by ID.",
        operation_summary="Delete Product-Course Mapping",
        tags=['Product-Course Mappings'],
        responses={
            204: openapi.Response(description="Mapping deleted successfully"),
            404: openapi.Response(description="Mapping not found"),
        },
    )
    def delete(self, request, pk):
        mapping = self.get_object(pk)
        if mapping is None:
            return Response({"detail": "Product-Course mapping not found."}, status=status.HTTP_404_NOT_FOUND)
        mapping.delete()
        return Response({"detail": "Product-Course mapping deleted successfully."}, status=status.HTTP_204_NO_CONTENT)
