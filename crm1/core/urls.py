from django.urls import path
from . import views 

urlpatterns = [
    path('', views.home),
    path('customers/<str:pk_test>/', views.customers, name='customer'),
    path('products/', views.products, name='products'),
    path('dashboard/', views.dashboard, name='dashboard'),
    
]