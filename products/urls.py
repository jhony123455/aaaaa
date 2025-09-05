from django.urls import path
from . import views

urlpatterns = [
    # Categorías
    path('categories/', views.CategoryListView.as_view(), name='category-list'),
    path('categories/<int:pk>/', views.CategoryDetailView.as_view(), name='category-detail'),
    path('categories/list/', views.product_categories, name='product-categories'),
    
    # Productos
    path('', views.ProductListView.as_view(), name='product-list'),
    path('<int:pk>/', views.ProductDetailView.as_view(), name='product-detail'),
    
    # Reviews
    path('<int:product_id>/reviews/', views.product_reviews, name='product-reviews'),
    path('<int:product_id>/reviews/add/', views.add_review, name='add-review'),
]

