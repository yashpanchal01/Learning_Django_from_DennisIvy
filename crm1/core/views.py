from django.shortcuts import render
from django.http import HttpResponse
from .models import *

def home(request):
    return render(request, 'core/base.html')

def dashboard(request):
    customers = Customer.objects.all()
    orders = Order.objects.all() # Fetches all, orders by newest first, and takes the top 5

    total_orders = orders.count()
    delivered_orders = orders.filter(status='Delivered').count()
    pending_orders = orders.filter(status='Pending').count()

    context = {
            'customers':customers,
            'orders':orders,
            'total_orders':total_orders,
            'delivered_orders':delivered_orders,
            'pending_orders':pending_orders}
            
    return render(request, 'core/dashboard.html', context)

def products(request):
    
    products = Product.objects.all()
    return render(request, 'core/products.html', {'products':products})

def customers(request, pk_test):
    customer = Customer.objects.get(id=pk_test)
    orders = customer.order_set.all()
    order_count = orders.count()
    
    context = {
            'customer':customer,
            'orders':orders,
            'order_count':order_count 
            }
    
    return render(request, 'core/customers.html', context)