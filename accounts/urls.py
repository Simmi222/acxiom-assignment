from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('login/', views.login_view, name='login'),
    path('user/signup/', views.user_signup, name='user_signup'),
    path('vendor/signup/', views.vendor_signup, name='vendor_signup'),
    path('logout/', views.logout_view, name='logout'),
    path('admin/dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('vendor/dashboard/', views.vendor_dashboard, name='vendor_dashboard'),
    path('user/dashboard/', views.user_dashboard, name='user_dashboard'),
]
