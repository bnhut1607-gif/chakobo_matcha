from django.contrib import admin
from .models import Order, OrderItem

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ['name', 'price', 'quantity', 'subtotal']
    def subtotal(self, obj):
        return f"{obj.subtotal():,} ₫"
    subtotal.short_description = "Thành tiền"

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'customer_name', 'user', 'customer_phone', 'total_price', 'status', 'created_at']
    list_filter = ['status', 'created_at']
    search_fields = ['customer_name', 'customer_email', 'customer_phone', 'user__username']
    list_editable = ['status']
    inlines = [OrderItemInline]
    readonly_fields = ['session_key', 'total_price', 'created_at']
