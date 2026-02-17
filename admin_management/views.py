from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_http_methods
from accounts.models import CustomUser, Vendor, Membership
from accounts.forms import CustomUserChangeForm, VendorSignUpForm
from .forms import MembershipForm, VendorMembershipForm
from datetime import timedelta
from django.utils import timezone


# Admin - Maintain User
@login_required(login_url='login')
def maintain_user(request):
    if request.user.user_type != 'admin':
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('home')
    
    users = CustomUser.objects.filter(user_type='user')
    
    context = {
        'users': users,
    }
    return render(request, 'admin_management/maintain_user.html', context)


# Admin - Add User
@login_required(login_url='login')
@require_http_methods(["GET", "POST"])
def add_user(request):
    if request.user.user_type != 'admin':
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('home')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        if CustomUser.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists!')
        elif CustomUser.objects.filter(email=email).exists():
            messages.error(request, 'Email already exists!')
        else:
            user = CustomUser.objects.create_user(
                username=username,
                email=email,
                password=password,
                user_type='user'
            )
            
            # Create cart for user
            from cart.models import Cart
            Cart.objects.create(user=user)
            
            messages.success(request, 'User added successfully!')
            return redirect('maintain_user')
    
    return render(request, 'admin_management/add_user.html')


# Admin - Update User
@login_required(login_url='login')
@require_http_methods(["GET", "POST"])
def update_user(request, user_id):
    if request.user.user_type != 'admin':
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('home')
    
    user = get_object_or_404(CustomUser, id=user_id, user_type='user')
    
    if request.method == 'POST':
        form = CustomUserChangeForm(request.POST, instance=user)
        if form.is_valid():
            form.save()
            messages.success(request, 'User updated successfully!')
            return redirect('maintain_user')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = CustomUserChangeForm(instance=user)
    
    context = {
        'form': form,
        'user': user,
    }
    return render(request, 'admin_management/update_user.html', context)


# Admin - Delete User
@login_required(login_url='login')
@require_http_methods(["POST"])
def delete_user(request, user_id):
    if request.user.user_type != 'admin':
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('home')
    
    user = get_object_or_404(CustomUser, id=user_id, user_type='user')
    user.delete()
    messages.success(request, 'User deleted successfully!')
    return redirect('maintain_user')


# Admin - Add User Membership
@login_required(login_url='login')
@require_http_methods(["GET", "POST"])
def add_user_membership(request):
    if request.user.user_type != 'admin':
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('home')
    
    users = CustomUser.objects.filter(user_type='user')
    
    if request.method == 'POST':
        user_id = request.POST.get('user')
        duration = int(request.POST.get('duration', 6))
        membership_type = request.POST.get('membership_type', 'basic')
        price = request.POST.get('price', 0)
        
        user = get_object_or_404(CustomUser, id=user_id, user_type='user')
        
        end_date = timezone.now() + timedelta(days=30*duration)
        
        Membership.objects.create(
            user=user,
            membership_type=membership_type,
            duration_months=duration,
            price=price,
            end_date=end_date,
            status='active'
        )
        
        messages.success(request, 'Membership added successfully!')
        return redirect('maintain_user')
    
    context = {
        'users': users,
    }
    return render(request, 'admin_management/add_user_membership.html', context)


# Admin - Update User Membership
@login_required(login_url='login')
@require_http_methods(["GET", "POST"])
def update_user_membership(request, membership_id):
    if request.user.user_type != 'admin':
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('home')
    
    membership = get_object_or_404(Membership, id=membership_id, user__user_type='user')
    
    if request.method == 'POST':
        form = MembershipForm(request.POST, instance=membership)
        if form.is_valid():
            form.save()
            messages.success(request, 'Membership updated successfully!')
            return redirect('maintain_user')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = MembershipForm(instance=membership)
    
    context = {
        'form': form,
        'membership': membership,
    }
    return render(request, 'admin_management/update_membership.html', context)


# Admin - Maintain Vendor
@login_required(login_url='login')
def maintain_vendor(request):
    if request.user.user_type != 'admin':
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('home')
    
    vendors = Vendor.objects.all()
    
    context = {
        'vendors': vendors,
    }
    return render(request, 'admin_management/maintain_vendor.html', context)


# Admin - Add Vendor
@login_required(login_url='login')
@require_http_methods(["GET", "POST"])
def add_vendor(request):
    if request.user.user_type != 'admin':
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('home')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        if CustomUser.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists!')
        elif CustomUser.objects.filter(email=email).exists():
            messages.error(request, 'Email already exists!')
        else:
            user = CustomUser.objects.create_user(
                username=username,
                email=email,
                password=password,
                user_type='vendor'
            )
            
            Vendor.objects.create(
                user=user,
                shop_name=request.POST.get('shop_name'),
                category=request.POST.get('category'),
                contact_number=request.POST.get('contact_number'),
                address=request.POST.get('address'),
                city=request.POST.get('city'),
                state=request.POST.get('state'),
                pin_code=request.POST.get('pin_code'),
            )
            
            messages.success(request, 'Vendor added successfully!')
            return redirect('maintain_vendor')
    
    return render(request, 'admin_management/add_vendor.html')


# Admin - Update Vendor
@login_required(login_url='login')
@require_http_methods(["GET", "POST"])
def update_vendor(request, vendor_id):
    if request.user.user_type != 'admin':
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('home')
    
    vendor = get_object_or_404(Vendor, id=vendor_id)
    
    if request.method == 'POST':
        form = VendorSignUpForm(request.POST, request.FILES, instance=vendor)
        if form.is_valid():
            form.save()
            messages.success(request, 'Vendor updated successfully!')
            return redirect('maintain_vendor')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = VendorSignUpForm(instance=vendor)
    
    context = {
        'form': form,
        'vendor': vendor,
    }
    return render(request, 'admin_management/update_vendor.html', context)


# Admin - Delete Vendor
@login_required(login_url='login')
@require_http_methods(["POST"])
def delete_vendor(request, vendor_id):
    if request.user.user_type != 'admin':
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('home')
    
    vendor = get_object_or_404(Vendor, id=vendor_id)
    vendor.user.delete()
    messages.success(request, 'Vendor deleted successfully!')
    return redirect('maintain_vendor')


# Admin - Add Vendor Membership
@login_required(login_url='login')
@require_http_methods(["GET", "POST"])
def add_vendor_membership(request):
    if request.user.user_type != 'admin':
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('home')
    
    vendors = Vendor.objects.all()
    
    if request.method == 'POST':
        vendor_id = request.POST.get('vendor')
        duration = int(request.POST.get('duration', 6))
        membership_type = request.POST.get('membership_type', 'basic')
        price = request.POST.get('price', 0)
        
        vendor = get_object_or_404(Vendor, id=vendor_id)
        
        end_date = timezone.now() + timedelta(days=30*duration)
        
        Membership.objects.create(
            vendor=vendor,
            membership_type=membership_type,
            duration_months=duration,
            price=price,
            end_date=end_date,
            status='active'
        )
        
        messages.success(request, 'Vendor membership added successfully!')
        return redirect('maintain_vendor')
    
    context = {
        'vendors': vendors,
    }
    return render(request, 'admin_management/add_vendor_membership.html', context)


# Admin - Update Vendor Membership
@login_required(login_url='login')
@require_http_methods(["GET", "POST"])
def update_vendor_membership(request, membership_id):
    if request.user.user_type != 'admin':
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('home')
    
    membership = get_object_or_404(Membership, id=membership_id, vendor__isnull=False)
    
    if request.method == 'POST':
        form = VendorMembershipForm(request.POST, instance=membership)
        if form.is_valid():
            form.save()
            messages.success(request, 'Vendor membership updated successfully!')
            return redirect('maintain_vendor')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = VendorMembershipForm(instance=membership)
    
    context = {
        'form': form,
        'membership': membership,
    }
    return render(request, 'admin_management/update_vendor_membership.html', context)

