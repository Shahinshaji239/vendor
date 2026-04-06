from django.urls import path
from . import views

app_name = 'products'

urlpatterns = [
    path('', views.product_list, name='list'),
    path('add/', views.product_add, name='add'),
    path('edit/<int:id>/', views.product_edit, name='edit'),
    path('delete/<int:id>/', views.product_delete, name='delete'),
    path('<int:id>/', views.product_detail, name='detail'),
]
