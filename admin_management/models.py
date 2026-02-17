from django.db import models
from accounts.models import CustomUser, Vendor

# Admin Activity Log Model
class AdminActivity(models.Model):
    ACTION_CHOICES = (
        ('user_added', 'User Added'),
        ('user_updated', 'User Updated'),
        ('user_deleted', 'User Deleted'),
        ('vendor_added', 'Vendor Added'),
        ('vendor_updated', 'Vendor Updated'),
        ('vendor_deleted', 'Vendor Deleted'),
        ('membership_added', 'Membership Added'),
        ('membership_updated', 'Membership Updated'),
        ('membership_deleted', 'Membership Deleted'),
    )
    
    admin = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='admin_activities')
    action = models.CharField(max_length=50, choices=ACTION_CHOICES)
    target_user = models.ForeignKey(CustomUser, on_delete=models.SET_NULL, blank=True, null=True, related_name='user_activities')
    target_vendor = models.ForeignKey(Vendor, on_delete=models.SET_NULL, blank=True, null=True, related_name='vendor_activities')
    details = models.JSONField(blank=True, null=True)
    timestamp = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-timestamp']
        verbose_name = 'Admin Activity'
        verbose_name_plural = 'Admin Activities'
    
    def __str__(self):
        return f"{self.admin.username} - {self.action} - {self.timestamp}"
