from django.shortcuts import render
from .models import PolicyPage

def page(request, page_type):
    policy = PolicyPage.objects.filter(page_type=page_type).first()
    return render(request, 'policy/policy.html', {'policy': policy, 'page_type': page_type})
