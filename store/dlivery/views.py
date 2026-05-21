from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Courier
from .forms import CourierForm

# ---- الاستدعاءات الجديدة الخاصة بالكلاسات المتقدمة ----
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy

from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin # أضفنا هذه الأداة

# ==========================================
# 🌟 الكلاسات المتقدمة الجديدة (CBVs) 🌟
# ==========================================

# 1. قائمة المناديب
class CourierListView(LoginRequiredMixin, ListView):
    model = Courier
    template_name = 'dlivery/courier_list.html'
    context_object_name = 'couriers'
    login_url = 'login'

# كلاس الإضافة
class CourierCreateView(LoginRequiredMixin, UserPassesTestMixin, CreateView): # ✅ أضفنا الميكسن هنا
    model = Courier
    template_name = 'dlivery/courier_register.html'
    fields = ['name', 'phone', 'vehicle_type']
    success_url = reverse_lazy('courier_list')
    login_url = 'login'

    # ✅ التحقق: هل هو مدير؟
    def test_func(self):
        return self.request.user.is_superuser

# كلاس التعديل
class CourierUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView): # ✅ أضفنا الميكسن هنا
    model = Courier
    template_name = 'dlivery/courier_form.html'
    fields = ['name', 'phone', 'vehicle_type']
    success_url = reverse_lazy('courier_list')
    login_url = 'login'

    # ✅ التحقق: هل هو مدير؟
    def test_func(self):
        return self.request.user.is_superuser

# 4. حذف مندوب
# كلاس الحذف (تمت حمايته سابقاً)
class CourierDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Courier
    template_name = 'dlivery/courier_confirm_delete.html'
    success_url = reverse_lazy('courier_list')
    login_url = 'login'

    # ✅ التحقق: هل هو مدير؟
    def test_func(self):
        return self.request.user.is_superuser


# ==========================================
# 🛑 الدوال العادية (الطريقة التقليدية - معطلة كمرجع) 🛑
# ==========================================

# @login_required(login_url='login')
# def courier_list(request):
#     couriers = Courier.objects.all()
#     return render(request, 'dlivery/courier_list.html', {'couriers': couriers})

# @login_required(login_url='login')
# def courier_create(request):
#     if request.method == 'POST':
#         form = CourierForm(request.POST)
#         if form.is_valid():
#             form.save()
#             return redirect('courier_list')
#     else:
#         form = CourierForm()
#     return render(request, 'dlivery/courier_register.html', {'form': form})

# @login_required(login_url='login')
# def courier_update(request, id):
#     courier = get_object_or_404(Courier, id=id)
#     if request.method == 'POST':
#         form = CourierForm(request.POST, instance=courier)
#         if form.is_valid():
#             form.save()
#             return redirect('courier_list')
#     else:
#         form = CourierForm(instance=courier)
#     return render(request, 'dlivery/courier_form.html', {'form': form})

# @login_required(login_url='login')
# def courier_delete(request, id):
#     courier = get_object_or_404(Courier, id=id)
#     if request.method == 'POST':
#         courier.delete()
#         return redirect('courier_list')
#     return render(request, 'dlivery/courier_confirm_delete.html', {'object': courier})

# ==========================================
# 🌟 واجهات برمجة التطبيقات (APIs - REST Framework) 🌟
# ==========================================
from rest_framework import generics
from .serializers import CourierSerializer
from rest_framework.permissions import IsAuthenticated

# 1. عرض جميع المناديب (GET) وإضافة مندوب جديد (POST)
class CourierListCreateAPI(generics.ListCreateAPIView):
    queryset = Courier.objects.all()
    serializer_class = CourierSerializer
    permission_classes = [IsAuthenticated]      

# 2. عرض، تعديل، وحذف مندوب واحد بناءً على رقم الـ ID
class CourierDetailAPI(generics.RetrieveUpdateDestroyAPIView):
    queryset = Courier.objects.all()
    serializer_class = CourierSerializer
    permission_classes = [IsAuthenticated]
