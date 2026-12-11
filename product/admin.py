from django.contrib import admin
from .models import Product, ProductCategory

@admin.register(ProductCategory)
class ProductCategoryAdmin(admin.ModelAdmin):
    list_display = ['name']

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'price', 'price_original', 'is_featured', 'available']
    list_filter = ['category', 'is_featured', 'available']
    search_fields = ['title', 'description']
    prepopulated_fields = {'slug': ('title',)}
    fieldsets = (
        ('Thông tin cơ bản', {
            'fields': ('category', 'title', 'slug', 'is_featured', 'available')
        }),
        ('Hình ảnh', {
            'fields': ('image', 'image_2', 'image_3', 'image_4')
        }),
        ('Giá', {
            'fields': ('price', 'price_original')
        }),
        ('Nội dung', {
            'fields': ('description', 'detail', 'usage', 'ingredients')
        }),
        ('Thông số', {
            'fields': ('weight', 'origin')
        }),
    )
