from django.urls import path
from . import views

urlpatterns = [
    path('checkout/', views.checkout, name='checkout'),
    path('success/<int:order_id>/', views.order_success, name='order_success'),
    path('user/status/', views.user_order_status, name='user_order_status'),
    path('vendor/status/', views.product_status, name='product_status'),
    path('vendor/<int:order_id>/update/', views.update_order_status, name='update_order_status'),
    path('vendor/transactions/', views.vendor_transactions, name='vendor_transactions'),
]
