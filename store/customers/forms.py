# customers/forms.py
from django import forms
from .models import Customer

class CustomerRegistrationForm(forms.ModelForm):
    class Meta:
        model = Customer
        # ✅ يجب أن يكون 'department' موجوداً داخل هذه القائمة
        fields = ['first_name', 'last_name', 'email', 'age', 'department']