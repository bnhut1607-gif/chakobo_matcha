from django.shortcuts import render, get_object_or_404
from .models import Product, ProductCategory

def index(request):
    category_id = request.GET.get('category')
    categories = ProductCategory.objects.all()
    products = Product.objects.filter(available=True)
    if category_id:
        products = products.filter(category_id=category_id)
    return render(request, 'product/product.html', {
        'products': products,
        'categories': categories,
        'selected_category': category_id,
    })

def detail(request, slug):
    product = get_object_or_404(Product, slug=slug)
    related = Product.objects.filter(
        available=True, category=product.category
    ).exclude(pk=product.pk)[:4]
    return render(request, 'product/detail.html', {
        'product': product,
        'related': related,
    })
