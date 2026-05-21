from django.contrib import admin
from .models import Courier  # ✅ نستدعي جدول المندوب فقط

# تسجيل جدول المناديب في لوحة التحكم
admin.site.register(Courier)