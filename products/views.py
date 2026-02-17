from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_http_methods
from .models import Product, RequestItem, Vendor
from .forms import ProductForm, RequestItemForm


# Vendor - View all products
@login_required(login_url='login')
def vendor_items(request):
    if request.user.user_type != 'vendor':
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('home')
    
    try:
        vendor = request.user.vendor_profile
    except:
        messages.error(request, 'Vendor profile not found.')
        return redirect('home')
    
    products = vendor.products.all()
    context = {
        'vendor': vendor,
        'products': products,
    }
    return render(request, 'products/vendor_items.html', context)


# Vendor - Add new product
@login_required(login_url='login')
@require_http_methods(["GET", "POST"])
def add_product(request):
    if request.user.user_type != 'vendor':
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('home')
    
    try:
        vendor = request.user.vendor_profile
    except:
        messages.error(request, 'Vendor profile not found.')
        return redirect('home')
    
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save(commit=False)
            product.vendor = vendor
            product.save()
            messages.success(request, 'Product added successfully!')
            return redirect('vendor_items')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = ProductForm()
    
    context = {
        'form': form,
        'vendor': vendor,
    }
    return render(request, 'products/add_product.html', context)


# Vendor - Edit product
@login_required(login_url='login')
@require_http_methods(["GET", "POST"])
def edit_product(request, product_id):
    if request.user.user_type != 'vendor':
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('home')
    
    try:
        vendor = request.user.vendor_profile
    except:
        messages.error(request, 'Vendor profile not found.')
        return redirect('home')
    
    product = get_object_or_404(Product, id=product_id, vendor=vendor)
    
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, 'Product updated successfully!')
            return redirect('vendor_items')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = ProductForm(instance=product)
    
    context = {
        'form': form,
        'product': product,
        'vendor': vendor,
    }
    return render(request, 'products/edit_product.html', context)


# Vendor - Delete product
@login_required(login_url='login')
@require_http_methods(["POST"])
def delete_product(request, product_id):
    if request.user.user_type != 'vendor':
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('home')
    
    try:
        vendor = request.user.vendor_profile
    except:
        messages.error(request, 'Vendor profile not found.')
        return redirect('home')
    
    product = get_object_or_404(Product, id=product_id, vendor=vendor)
    product.delete()
    messages.success(request, 'Product deleted successfully!')
    return redirect('vendor_items')


# User - Browse vendors by category
@login_required(login_url='login')
def vendor_list(request):
    if request.user.user_type != 'user':
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('home')
    
    category = request.GET.get('category', '')
    
    if category:
        vendors = Vendor.objects.filter(category=category, is_active=True)
    else:
        vendors = Vendor.objects.filter(is_active=True)
    
    context = {
        'vendors': vendors,
        'selected_category': category,
        'categories': Vendor.CATEGORY_CHOICES,
    }
    return render(request, 'products/vendor_list.html', context)


# User - View vendor products
@login_required(login_url='login')
def vendor_products(request, vendor_id):
    if request.user.user_type != 'user':
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('home')
    
    vendor = get_object_or_404(Vendor, id=vendor_id, is_active=True)
    products = vendor.products.filter(is_active=True)
    
    context = {
        'vendor': vendor,
        'products': products,
    }
    return render(request, 'products/vendor_products.html', context)


# Vendor - Request items page
@login_required(login_url='login')
def request_items(request):
    if request.user.user_type != 'vendor':
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('home')
    
    try:
        vendor = request.user.vendor_profile
    except:
        messages.error(request, 'Vendor profile not found.')
        return redirect('home')
    
    requests_list = vendor.requested_items.all()
    
    context = {
        'vendor': vendor,
        'requests': requests_list,
    }
    return render(request, 'products/request_items.html', context)

