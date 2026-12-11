from django.contrib import admin
from .models import AboutSection, CoreValue, BrandStory, BrandStoryPoint

@admin.register(AboutSection)
class AboutAdmin(admin.ModelAdmin):
    list_display = ['title']

@admin.register(CoreValue)
class CoreValueAdmin(admin.ModelAdmin):
    list_display = ['title', 'icon']

class PointInline(admin.TabularInline):
    model = BrandStoryPoint
    extra = 1

@admin.register(BrandStory)
class BrandStoryAdmin(admin.ModelAdmin):
    list_display = ['title', 'is_active']
    inlines = [PointInline]
