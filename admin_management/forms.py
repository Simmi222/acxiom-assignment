from django import forms
from accounts.models import Membership


class MembershipForm(forms.ModelForm):
    class Meta:
        model = Membership
        fields = ['membership_type', 'duration_months', 'price', 'end_date', 'status']
        widgets = {
            'membership_type': forms.Select(attrs={'class': 'form-control'}),
            'duration_months': forms.Select(attrs={'class': 'form-control'}),
            'price': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'end_date': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
            'status': forms.Select(attrs={'class': 'form-control'}),
        }


class VendorMembershipForm(forms.ModelForm):
    class Meta:
        model = Membership
        fields = ['membership_type', 'duration_months', 'price', 'end_date', 'status']
        widgets = {
            'membership_type': forms.Select(attrs={'class': 'form-control'}),
            'duration_months': forms.Select(attrs={'class': 'form-control'}),
            'price': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'end_date': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
            'status': forms.Select(attrs={'class': 'form-control'}),
        }
