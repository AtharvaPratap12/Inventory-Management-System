from django.urls import path
from .import views

urlpatterns = [
    path('dashboard/',views.index, name = 'dashboard-index'),
    path('customers/', views.customers, name = 'dashboard-customers'),
    path('customers/<int:pk>/details/', views.customers_details, name = 'dashboard-customers-details'),
    path('products/', views.products, name = 'dashboard-products'),
    path('products/<int:pk>/delete/', views.products_delete, name = 'dashboard-products-delete'),
    path('products/<int:pk>/update/', views.products_update, name = 'dashboard-products-update'),
    path('order/', views.order, name = 'dashboard-order'),
    
]
