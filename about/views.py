from django.shortcuts import render
from .models import AboutSection, CoreValue, BrandStory

def aboutus(request):
    context = {
        'about': AboutSection.objects.first(),
        'core_values': CoreValue.objects.all(),
        'story': BrandStory.objects.filter(is_active=True).prefetch_related('points').first(),
    }
    return render(request, 'about/about.html', context)
