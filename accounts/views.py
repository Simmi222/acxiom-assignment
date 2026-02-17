from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_http_methods
from .models import CustomUser, Vendor, Membership
from .forms import SignUpForm, VendorSignUpForm, CustomUserCreationForm, CustomUserChangeForm
from datetime import datetime, timedelta
from django.utils import timezone


# Home Page
def home(request):
    return render(request, 'accounts/index.html')


# Login View - Handles all three user types
@require_http_methods(["GET", "POST"])
def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user_type = request.POST.get('user_type')
        
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            # Check if user type matches
            if user.user_type == user_type:
                login(request, user)
                messages.success(request, f'Welcome back, {user.username}!')
                
                # Redirect based on user type
                if user.user_type == 'admin':
                    return redirect('admin_dashboard')
                elif user.user_type == 'vendor':
                    return redirect('vendor_dashboard')
                else:
                    return redirect('user_dashboard')
            else:
                messages.error(request, f'Invalid user type. You are registered as {user.user_type.title()}.')
        else:
            messages.error(request, 'Invalid username or password.')
    
    return render(request, 'accounts/login.html')


# Signup View - User Registration
@require_http_methods(["GET", "POST"])
def user_signup(request):
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.user_type = 'user'
            user.set_password(form.cleaned_data['password'])
            user.save()
            
            # Create cart for the user
            from cart.models import Cart
            Cart.objects.create(user=user)
            
            messages.success(request, 'User account created successfully! Please log in.')
            return redirect('login')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = SignUpForm()
    
    return render(request, 'accounts/user_signup.html', {'form': form})


# Vendor Signup View
@require_http_methods(["GET", "POST"])
def vendor_signup(request):
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        user_form = SignUpForm(request.POST)
        vendor_form = VendorSignUpForm(request.POST, request.FILES)
        
        if user_form.is_valid() and vendor_form.is_valid():
            user = user_form.save(commit=False)
            user.user_type = 'vendor'
            user.set_password(user_form.cleaned_data['password'])
            user.save()
            
            # Create vendor profile
            vendor = vendor_form.save(commit=False)
            vendor.user = user
            vendor.save()
            
            messages.success(request, 'Vendor account created successfully! Please log in.')
            return redirect('login')
        else:
            for field, errors in user_form.errors.items():
                for error in errors:
                    messages.error(request, f'User - {field}: {error}')
            for field, errors in vendor_form.errors.items():
                for error in errors:
                    messages.error(request, f'Vendor - {field}: {error}')
    else:
        user_form = SignUpForm()
        vendor_form = VendorSignUpForm()
    
    return render(request, 'accounts/vendor_signup.html', {
        'user_form': user_form,
        'vendor_form': vendor_form
    })


# Logout View
@login_required(login_url='login')
def logout_view(request):
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('login')


# Dashboard Views
@login_required(login_url='login')
def admin_dashboard(request):
    if request.user.user_type != 'admin':
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('home')
    
    context = {
        'total_users': CustomUser.objects.filter(user_type='user').count(),
        'total_vendors': Vendor.objects.count(),
    }
    return render(request, 'accounts/admin_dashboard.html', context)


@login_required(login_url='login')
def vendor_dashboard(request):
    if request.user.user_type != 'vendor':
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('home')
    
    try:
        vendor = request.user.vendor_profile
    except:
        messages.error(request, 'Vendor profile not found.')
        return redirect('home')
    
    context = {
        'vendor': vendor,
        'products_count': vendor.products.count(),
        'orders_count': vendor.orders.count(),
    }
    return render(request, 'accounts/vendor_dashboard.html', context)


@login_required(login_url='login')
def user_dashboard(request):
    if request.user.user_type != 'user':
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('home')
    
    context = {
        'user': request.user,
    }
    return render(request, 'accounts/user_dashboard.html', context)

