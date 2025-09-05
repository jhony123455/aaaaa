from rest_framework import generics, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticatedOrReadOnly, IsAuthenticated
from django.shortcuts import get_object_or_404
from .models import Category, Product, Review
from .serializers import CategorySerializer, ProductSerializer, ProductListSerializer, ReviewSerializer


class CategoryListView(generics.ListCreateAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class CategoryDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class ProductListView(generics.ListCreateAPIView):
    queryset = Product.objects.filter(is_available=True)
    serializer_class = ProductListSerializer
    
    def get_queryset(self):
        queryset = super().get_queryset()
        category = self.request.query_params.get('category', None)
        if category and category != 'Todos':
            queryset = queryset.filter(category__name=category)
        return queryset


class ProductDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer


@api_view(['GET'])
def product_categories(request):
    """Obtener todas las categorías disponibles"""
    categories = Category.objects.all().values_list('name', flat=True)
    categories_list = ['Todos'] + list(categories)
    return Response(categories_list)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def add_review(request, product_id):
    """Agregar una review a un producto"""
    product = get_object_or_404(Product, id=product_id)
    
    # Verificar si el usuario ya tiene una review para este producto
    existing_review = Review.objects.filter(product=product, user=request.user).first()
    if existing_review:
        return Response(
            {'error': 'Ya has dejado una review para este producto'}, 
            status=status.HTTP_400_BAD_REQUEST
        )
    
    serializer = ReviewSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save(user=request.user, product=product)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
def product_reviews(request, product_id):
    """Obtener todas las reviews de un producto"""
    product = get_object_or_404(Product, id=product_id)
    reviews = Review.objects.filter(product=product).order_by('-created_at')
    serializer = ReviewSerializer(reviews, many=True)
    return Response(serializer.data)
