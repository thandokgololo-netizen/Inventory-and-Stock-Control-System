from django.contrib import admin

from .models import Category, Product

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'created_at', 'updated_at']
    search_fields = ['name', 'description']

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = [
        'name',
        'category',
        'barcode',
        'selling_price',
        'stock_quantity',
        'reorder_level',
        'is_low_stock',
    ]
    list_filter = ['category']
    search_fields = ['name', 'barcode']