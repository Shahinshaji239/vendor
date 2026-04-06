from django.urls import path, include
from django.shortcuts import redirect

urlpatterns = [
    path('vendor/', include('vendor.urls')),
    path('products/', include('products.urls')),
    path('', lambda request: redirect('products:list'), name='home'),
]
