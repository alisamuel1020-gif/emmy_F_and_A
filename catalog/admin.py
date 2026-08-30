from django.contrib import admin
from .models import Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'is_available', 'created_at')
    list_filter = ('category', 'is_available')
    list_editable = ('is_available',)
    search_fields = ('name', 'description')
    fields = ('name', 'category', 'price', 'image', 'description', 'is_available')
