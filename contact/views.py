from django.shortcuts import render, redirect
from .models import ContactMessage

def contact(request):
    success = False
    if request.method == 'POST':
        ContactMessage.objects.create(
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone', ''),
            subject=request.POST.get('subject', ''),
            message=request.POST.get('message'),
        )
        success = True
    return render(request, 'contact/contact.html', {'success': success})
