# customers/admin.py
from django.contrib import admin
from .models import Customer, Department 

# الطريقة المتقدمة لتسجيل النموذج وتخصيص طريقة عرضه
# تسجيل جدول الأقسام ليظهر في لوحة التحكم
admin.site.register(Department)

# تسجيل جدول العملاء (بالتنسيق الذي أخذناه سابقاً)
@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'email', 'department')



