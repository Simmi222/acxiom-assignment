from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_http_methods
from .models import Cart, CartItem
from products.models import Product


# View shopping cart
@login_required(login_url='login')
def view_cart(request):
    if request.user.user_type != 'user':
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('home')
    
    try:
        cart = request.user.cart
    except:
        cart = Cart.objects.create(user=request.user)
    
    items = cart.items.all()
    context = {
        'cart': cart,
        'items': items,
        'cart_total': cart.get_cart_total,
    }
    return render(request, 'cart/cart.html', context)


# Add to cart
@login_required(login_url='login')
@require_http_methods(["POST"])
def add_to_cart(request, product_id):
    if request.user.user_type != 'user':
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('home')
    
    product = get_object_or_404(Product, id=product_id)
    
    try:
        cart = request.user.cart
    except:
        cart = Cart.objects.create(user=request.user)
    
    # Check if item already in cart
    try:
        cart_item = cart.items.get(product=product)
        cart_item.quantity += 1
        cart_item.save()
    except CartItem.DoesNotExist:
        cart_item = CartItem.objects.create(
            cart=cart,
            product=product,
            quantity=1,
            price_at_time=product.price
        )
    
    messages.success(request, f'{product.name} added to cart!')
    return redirect('view_cart')


# Update quantity
@login_required(login_url='login')
@require_http_methods(["POST"])
def update_cart_item(request, item_id):
    if request.user.user_type != 'user':
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('home')
    
    try:
        cart = request.user.cart
    except:
        cart = Cart.objects.create(user=request.user)
    
    cart_item = get_object_or_404(CartItem, id=item_id, cart=cart)
    quantity = int(request.POST.get('quantity', 1))
    
    if quantity > 0:
        cart_item.quantity = quantity
        cart_item.save()
        messages.success(request, 'Cart updated!')
    
    return redirect('view_cart')


# Remove from cart
@login_required(login_url='login')
@require_http_methods(["POST"])
def remove_from_cart(request, item_id):
    if request.user.user_type != 'user':
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('home')
    
    try:
        cart = request.user.cart
    except:
        cart = Cart.objects.create(user=request.user)
    
    cart_item = get_object_or_404(CartItem, id=item_id, cart=cart)
    product_name = cart_item.product.name
    cart_item.delete()
    messages.success(request, f'{product_name} removed from cart!')
    
    return redirect('view_cart')


# Clear cart
@login_required(login_url='login')
@require_http_methods(["POST"])
def clear_cart(request):
    if request.user.user_type != 'user':
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('home')
    
    try:
        cart = request.user.cart
        cart.items.all().delete()
        messages.success(request, 'Cart cleared!')
    except:
        pass
    
    return redirect('view_cart')

