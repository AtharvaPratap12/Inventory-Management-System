from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from .models import Product, Order
from .forms import ProductForm, OrderForm
from django.contrib.auth.models import User
from django.contrib import messages




# Create your views here.
@login_required(login_url='user-login')
def index(request):
    orders = Order.objects.all()
    products = Product.objects.all()
    customers_count = User.objects.all().count()
    products_count = products.count()
    orders_count = orders.count()
    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            instance = form.save(commit=False)
            instance.staff = request.user
            instance.save()
            return redirect('dashboard-index')
    else:
        form = OrderForm()
    context = {
        'orders': orders,
        'form': form,
        'products': products,
        'customers_count': customers_count,
        'products_count': products_count,
        'orders_count': orders_count,
    }
    return render(request, 'dashboard/index.html', context)

@login_required(login_url='user-login')
def customers(request):
    customers = User.objects.all()
    customers_count = customers.count()
    products_count = Product.objects.all().count()
    orders_count = Order.objects.all().count()

    context = {
        'customers' : customers,
        'customers_count' : customers_count,
        'products_count' : products_count,
        'orders_count' : orders_count,
    }
    return render(request, 'dashboard/customers.html', context )

@login_required(login_url='user-login')
def customers_details(request, pk):
    customer = User.objects.get(id=pk)
    context = {
        'customer' : customer
    }
    return render(request, 'dashboard/customers_details.html', context)

@login_required(login_url='user-login')
def userlogin(request):
    return render(request, 'dashboard/userlogin.html')

@login_required(login_url='user-login')
def products(request):
    items = Product.objects.all()
    customers_count = User.objects.all().count()
    products_count = items.count()
    orders_count = Order.objects.all().count()
    #items = Product.objects.raw('SELECT * FROM dashboard_product')
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            product_name = form.cleaned_data.get('name')
            messages.success(request, f'{product_name} has been added to the inventory!')
            return redirect('dashboard-products')

    else:
        form = ProductForm()
    context = {
        'items' : items,
        'form' : form,
        'customers_count' : customers_count,
        'products_count' : products_count,
        'orders_count' : orders_count,
    }
    return render(request, 'dashboard/products.html', context )

@login_required(login_url='user-login')
def products_delete(request, pk):
    item = Product.objects.get(id=pk)
    if request.method == 'POST':
        item.delete()
        return redirect('dashboard-products')
    context = {
        'item': item
    }
    return render(request, 'dashboard/products_delete.html', context)

@login_required(login_url='user-login')
def products_update(request, pk):
    item = Product.objects.get(id=pk)

    if request.method == 'POST':
        form = ProductForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect('dashboard-products')
    else:
        form = ProductForm(instance=item)

    context = {
        'form': form,
        'item': item
    }

    return render(request, 'dashboard/products_update.html', context)


@login_required(login_url='user-login')
def order(request):
    orders = Order.objects.all()
    orders_count = orders.count()
    customers_count = User.objects.all().count()
    products_count = Product.objects.all().count()
    context = {
        'orders': orders,
        'orders_count': orders_count,
        'customers_count': customers_count,
        'products_count': products_count
    }
    return render(request, 'dashboard/order.html', context)

