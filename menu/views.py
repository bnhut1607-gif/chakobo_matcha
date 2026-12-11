from django.shortcuts import render
from .models import MenuCategory, MenuItem

def index(request):
    categories = MenuCategory.objects.prefetch_related('items').all()
    return render(request, 'menu/menu.html', {'categories': categories})
