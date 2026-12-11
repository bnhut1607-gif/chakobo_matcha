from django.shortcuts import render, get_object_or_404
from .models import News, NewsCategory

def index(request):
    news_list = News.objects.select_related('category').all()
    categories = NewsCategory.objects.all()
    return render(request, 'news/news.html', {'news_list': news_list, 'categories': categories})

def detail(request, pk):
    item = get_object_or_404(News, pk=pk)
    return render(request, 'news/news_detail.html', {'item': item})
