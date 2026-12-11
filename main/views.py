from django.shortcuts import render
from .models import HeroSlide
from about.models import AboutSection, CoreValue, BrandStory
from product.models import Product
from menu.models import MenuItem, MenuCategory
from news.models import News

def index(request):
    context = {
        'slides': HeroSlide.objects.all(),
        'about': AboutSection.objects.first(),
        'core_values': CoreValue.objects.all(),
        'featured_products': Product.objects.filter(is_featured=True)[:6],
        'menu_categories': MenuCategory.objects.prefetch_related('items')[:4],
        'featured_menu': MenuItem.objects.filter(is_featured=True)[:6],
        'story': BrandStory.objects.filter(is_active=True).prefetch_related('points').first(),
        'latest_news': News.objects.all()[:3],
    }
    return render(request, 'main/index.html', context)
