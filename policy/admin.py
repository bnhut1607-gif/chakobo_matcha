from django.contrib import admin
from .models import PolicyPage
@admin.register(PolicyPage)
class PolicyAdmin(admin.ModelAdmin):
    list_display = ['title', 'page_type', 'updated_at']
