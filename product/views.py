from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from .models import Product
from .serializers import ProductSerializer


vendor_id_param = openapi.Parameter(
    'vendor_id', openapi.IN_QUERY,
    description="Filter products by vendor ID (via VendorProductMapping).",
    type=openapi.TYPE_INTEGER,
    required=False,
)


class ProductListCreateView(APIView):
    """
    GET  /api/products/             — List all products (optionally filter by vendor_id)
    POST /api/products/             — Create a new product
    """

    @swagger_auto_schema(
        operation_description="Retrieve a list of all products. Optionally filter by vendor_id via mapping.",
        operation_summary="List Products",
        tags=['Products'],
        manual_parameters=[vendor_id_param],
        responses={200: ProductSerializer(many=True)},
    )
    def get(self, request):
        vendor_id = request.query_params.get('vendor_id')
        products = Product.objects.all()
        if vendor_id:
            from vendor_product_mapping.models import VendorProductMapping
            product_ids = VendorProductMapping.objects.filter(
                vendor_id=vendor_id, is_active=True
            ).values_list('product_id', flat=True)
            products = products.filter(id__in=product_ids)
        serializer = ProductSerializer(products, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @swagger_auto_schema(
        operation_description="Create a new product.",
        operation_summary="Create Product",
        tags=['Products'],
        request_body=ProductSerializer,
        responses={
            201: ProductSerializer,
            400: openapi.Response(description="Validation error"),
        },
    )
    def post(self, request):
        serializer = ProductSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ProductDetailView(APIView):
    """
    GET    /api/products/{id}/  — Retrieve a product
    PUT    /api/products/{id}/  — Full update a product
    PATCH  /api/products/{id}/  — Partial update a product
    DELETE /api/products/{id}/  — Delete a product
    """

    def get_object(self, pk):
        try:
            return Product.objects.get(pk=pk)
        except Product.DoesNotExist:
            return None

    @swagger_auto_schema(
        operation_description="Retrieve a specific product by ID.",
        operation_summary="Get Product",
        tags=['Products'],
        responses={
            200: ProductSerializer,
            404: openapi.Response(description="Product not found"),
        },
    )
    def get(self, request, pk):
        product = self.get_object(pk)
        if product is None:
            return Response({"detail": "Product not found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = ProductSerializer(product)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @swagger_auto_schema(
        operation_description="Fully update a product by ID.",
        operation_summary="Update Product",
        tags=['Products'],
        request_body=ProductSerializer,
        responses={
            200: ProductSerializer,
            400: openapi.Response(description="Validation error"),
            404: openapi.Response(description="Product not found"),
        },
    )
    def put(self, request, pk):
        product = self.get_object(pk)
        if product is None:
            return Response({"detail": "Product not found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = ProductSerializer(product, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_description="Partially update a product by ID.",
        operation_summary="Partial Update Product",
        tags=['Products'],
        request_body=ProductSerializer,
        responses={
            200: ProductSerializer,
            400: openapi.Response(description="Validation error"),
            404: openapi.Response(description="Product not found"),
        },
    )
    def patch(self, request, pk):
        product = self.get_object(pk)
        if product is None:
            return Response({"detail": "Product not found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = ProductSerializer(product, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_description="Delete a product by ID.",
        operation_summary="Delete Product",
        tags=['Products'],
        responses={
            204: openapi.Response(description="Product deleted successfully"),
            404: openapi.Response(description="Product not found"),
        },
    )
    def delete(self, request, pk):
        product = self.get_object(pk)
        if product is None:
            return Response({"detail": "Product not found."}, status=status.HTTP_404_NOT_FOUND)
        product.delete()
        return Response({"detail": "Product deleted successfully."}, status=status.HTTP_204_NO_CONTENT)
