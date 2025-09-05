from django.urls import path
from . import views

urlpatterns = [
    # Órdenes autenticadas
    path('', views.OrderListView.as_view(), name='order-list'),
    path('<int:pk>/', views.OrderDetailView.as_view(), name='order-detail'),
    
    # Órdenes de invitados
    path('guest/', views.create_guest_order, name='create-guest-order'),
    
    # Actualizar estado (solo staff)
    path('<int:order_id>/status/', views.update_order_status, name='update-order-status'),
]

