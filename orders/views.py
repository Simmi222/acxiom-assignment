from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_http_methods
from .models import Order, OrderItem, DeliveryInfo, Transaction
from cart.models import Cart
from accounts.models import Vendor
from .forms import CheckoutForm, OrderStatusForm


# Checkout page
@login_required(login_url='login')
def checkout(request):
    if request.user.user_type != 'user':
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('home')
    
    try:
        cart = request.user.cart
        if not cart.items.exists():
            messages.error(request, 'Your cart is empty!')
            return redirect('view_cart')
    except:
        messages.error(request, 'Cart not found!')
        return redirect('view_cart')
    
    if request.method == 'POST':
        form = CheckoutForm(request.POST)
        if form.is_valid():
            # Create delivery info
            delivery_info_data = {
                'customer_name': form.cleaned_data['customer_name'],
                'email': form.cleaned_data['email'],
                'phone_number': form.cleaned_data['phone_number'],
                'address': form.cleaned_data['address'],
                'city': form.cleaned_data['city'],
                'state': form.cleaned_data['state'],
                'pin_code': form.cleaned_data['pin_code'],
            }
            
            # Get vendor from cart items
            first_item = cart.items.first()
            if not first_item:
                messages.error(request, 'Your cart is empty!')
                return redirect('view_cart')
            
            vendor = first_item.product.vendor
            
            # Create order
            order = Order.objects.create(
                user=request.user,
                vendor=vendor,
                grand_total=cart.get_cart_total,
                payment_method=form.cleaned_data['payment_method'],
                status='pending'
            )
            
            # Create order items
            for item in cart.items.all():
                OrderItem.objects.create(
                    order=order,
                    product=item.product,
                    quantity=item.quantity,
                    price=item.price_at_time,
                    total_price=item.get_item_total
                )
            
            # Create delivery info
            DeliveryInfo.objects.create(order=order, **delivery_info_data)
            
            # Create transaction
            Transaction.objects.create(
                order=order,
                vendor=vendor,
                user=request.user,
                amount=order.grand_total,
                transaction_type='purchase',
                status='pending'
            )
            
            # Clear cart
            cart.items.all().delete()
            
            messages.success(request, 'Order placed successfully!')
            return redirect('order_success', order_id=order.id)
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = CheckoutForm(initial={
            'customer_name': request.user.get_full_name() or request.user.username,
            'email': request.user.email,
        })
    
    context = {
        'form': form,
        'cart': cart,
        'cart_total': cart.get_cart_total,
    }
    return render(request, 'orders/checkout.html', context)


# Order success page
@login_required(login_url='login')
def order_success(request, order_id):
    if request.user.user_type != 'user':
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('home')
    
    order = get_object_or_404(Order, id=order_id, user=request.user)
    delivery_info = order.delivery_info
    
    context = {
        'order': order,
        'delivery_info': delivery_info,
    }
    return render(request, 'orders/order_success.html', context)


# User order status
@login_required(login_url='login')
def user_order_status(request):
    if request.user.user_type != 'user':
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('home')
    
    orders = request.user.orders.all()
    
    context = {
        'orders': orders,
    }
    return render(request, 'orders/user_order_status.html', context)


# Vendor product status 
@login_required(login_url='login')
def product_status(request):
    if request.user.user_type != 'vendor':
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('home')
    
    try:
        vendor = request.user.vendor_profile
    except:
        messages.error(request, 'Vendor profile not found.')
        return redirect('home')
    
    orders = vendor.orders.all()
    
    context = {
        'vendor': vendor,
        'orders': orders,
    }
    return render(request, 'orders/product_status.html', context)


# Vendor update order status
@login_required(login_url='login')
@require_http_methods(["GET", "POST"])
def update_order_status(request, order_id):
    if request.user.user_type != 'vendor':
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('home')
    
    try:
        vendor = request.user.vendor_profile
    except:
        messages.error(request, 'Vendor profile not found.')
        return redirect('home')
    
    order = get_object_or_404(Order, id=order_id, vendor=vendor)
    
    if request.method == 'POST':
        form = OrderStatusForm(request.POST, instance=order)
        if form.is_valid():
            form.save()
            messages.success(request, 'Order status updated successfully!')
            return redirect('product_status')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = OrderStatusForm(instance=order)
    
    context = {
        'form': form,
        'order': order,
    }
    return render(request, 'orders/update_status.html', context)


# Vendor transactions
@login_required(login_url='login')
def vendor_transactions(request):
    if request.user.user_type != 'vendor':
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('home')
    
    try:
        vendor = request.user.vendor_profile
    except:
        messages.error(request, 'Vendor profile not found.')
        return redirect('home')
    
    transactions = vendor.transactions.all()
    
    context = {
        'vendor': vendor,
        'transactions': transactions,
    }
    return render(request, 'orders/vendor_transactions.html', context)

