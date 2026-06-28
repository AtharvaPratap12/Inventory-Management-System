from django.contrib import admin
from .models import Product
from django.contrib.auth.models import Group
from .models import Order

admin.site.site_header = 'J@mes Inventory Dashboard'

class ProductAdmin(admin.ModelAdmin):
    list_display = ('name','category', 'quantity',)
    list_filter = ['category']

# Register your models here.
admin.site.register(Product)
admin.site.register(Order)