from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('customers/', include('customers.urls')),
    path('dlivery/', include('dlivery.urls')),  # ✅ تم تعديل الكلمة هنا إلى dlivery
]