from django.contrib import admin
from .models import Category, Product, Cart, CartItem


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'price', 'featured', 'in_stock', 'created_at']
    list_filter = ['category', 'featured', 'in_stock']
    search_fields = ['name', 'description']
    list_editable = ['price', 'featured', 'in_stock']
    ordering = ['-created_at']


class CartItemInline(admin.TabularInline):
    model = CartItem
    extra = 0
    readonly_fields = ['subtotal_formatted']
    fields = ['product', 'quantity', 'subtotal_formatted']


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ['session_key', 'item_count', 'total_formatted', 'created_at']
    readonly_fields = ['total_formatted', 'item_count', 'session_key', 'created_at']
    inlines = [CartItemInline]


@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    list_display = ['product', 'quantity', 'subtotal_formatted']
    list_filter = ['product__category']
