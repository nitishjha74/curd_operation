from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi

from .models import Product
from .serializers import ProductSerializer


class ProductListCreate(APIView):
    """
    List all products or create a new product.
    """

    @swagger_auto_schema(
        tags=["Products"],
        operation_summary="Get all products",
        operation_description="Retrieve a list of all products stored in the database.",
        responses={200: ProductSerializer(many=True)}
    )
    def get(self, request):
        products = Product.objects.all()
        serializer = ProductSerializer(products, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(
        tags=["Products"],
        operation_summary="Create a new product",
        operation_description="Add a new product to the database.",
        request_body=ProductSerializer,
        responses={
            201: ProductSerializer,
            400: "Validation errors"
        }
    )
    def post(self, request):
        serializer = ProductSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ProductDetail(APIView):
    """
    Retrieve, update or delete a specific product.
    """

    @swagger_auto_schema(
        tags=["Products"],
        operation_summary="Retrieve a single product",
        operation_description="Get details of a product using its ID.",
        responses={
            200: ProductSerializer,
            404: "Product not found"
        }
    )
    def get(self, request, pk):
        try:
            product = Product.objects.get(pk=pk)
        except Product.DoesNotExist:
            return Response({"error": "Product not found"}, status=404)

        serializer = ProductSerializer(product)
        return Response(serializer.data)

    @swagger_auto_schema(
        tags=["Products"],
        operation_summary="Update an existing product",
        operation_description="Update the fields of a product using its ID.",
        request_body=ProductSerializer,
        responses={
            200: ProductSerializer,
            400: "Validation errors",
            404: "Product not found"
        }
    )
    def put(self, request, pk):
        try:
            product = Product.objects.get(pk=pk)
        except Product.DoesNotExist:
            return Response({"error": "Product not found"}, status=404)

        serializer = ProductSerializer(product, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)

    @swagger_auto_schema(
        tags=["Products"],
        operation_summary="Delete a product",
        operation_description="Remove a product from the database using its ID.",
        responses={
            204: "Product deleted",
            404: "Product not found"
        }
    )
    def delete(self, request, pk):
        try:
            product = Product.objects.get(pk=pk)
        except Product.DoesNotExist:
            return Response({"error": "Product not found"}, status=404)

        product.delete()
        return Response({"message": "Product deleted"}, status=204)
