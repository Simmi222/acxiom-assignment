from django.db import models
from accounts.models import CustomUser
from products.models import Product

# Shopping Cart Model
class Cart(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name='cart')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Cart'
        verbose_name_plural = 'Carts'
    
    def __str__(self):
        return f"Cart of {self.user.username}"
    
    @property
    def get_cart_total(self):
        """Calculate total price of all items in cart"""
        total = 0
        for item in self.items.all():
            total += item.get_item_total
        return round(total, 2)
    
    @property
    def get_cart_count(self):
        """Get total number of items in cart"""
        return self.items.count()


# Cart Item Model
class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.IntegerField(default=1)
    price_at_time = models.DecimalField(max_digits=10, decimal_places=2)
    added_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-added_at']
        verbose_name = 'Cart Item'
        verbose_name_plural = 'Cart Items'
    
    def __str__(self):
        return f"{self.product.name} x {self.quantity}"
    
    @property
    def get_item_total(self):
        """Calculate total price for this item"""
        return self.quantity * self.price_at_time
