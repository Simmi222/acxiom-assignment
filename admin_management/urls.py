from django.urls import path
from . import views

urlpatterns = [
    # User management
    path('maintain/user/', views.maintain_user, name='maintain_user'),
    path('add/user/', views.add_user, name='add_user'),
    path('update/user/<int:user_id>/', views.update_user, name='update_user'),
    path('delete/user/<int:user_id>/', views.delete_user, name='delete_user'),
    path('add/user/membership/', views.add_user_membership, name='add_user_membership'),
    path('update/user/membership/<int:membership_id>/', views.update_user_membership, name='update_user_membership'),
    
    # Vendor management
    path('maintain/vendor/', views.maintain_vendor, name='maintain_vendor'),
    path('add/vendor/', views.add_vendor, name='add_vendor'),
    path('update/vendor/<int:vendor_id>/', views.update_vendor, name='update_vendor'),
    path('delete/vendor/<int:vendor_id>/', views.delete_vendor, name='delete_vendor'),
    path('add/vendor/membership/', views.add_vendor_membership, name='add_vendor_membership'),
    path('update/vendor/membership/<int:membership_id>/', views.update_vendor_membership, name='update_vendor_membership'),
]
