from django.urls import path
from . import views

urlpatterns = [
    # Vendor URLs
    path('vendor/items/', views.vendor_items, name='vendor_items'),
    path('vendor/add/', views.add_product, name='add_product'),
    path('vendor/<int:product_id>/edit/', views.edit_product, name='edit_product'),
    path('vendor/<int:product_id>/delete/', views.delete_product, name='delete_product'),
    path('vendor/requests/', views.request_items, name='request_items'),
    
    # User URLs
    path('vendors/', views.vendor_list, name='vendor_list'),
    path('vendor/<int:vendor_id>/', views.vendor_products, name='vendor_products'),
]
