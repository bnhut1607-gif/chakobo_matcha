# accounts/views.py
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User, Group
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import UserProfile
def register_view(request):
    if request.user.is_authenticated:
        return redirect('/')

    if request.method == 'POST':
        username  = request.POST.get('username', '').strip()
        email     = request.POST.get('email', '').strip()
        password1 = request.POST.get('password1', '')
        password2 = request.POST.get('password2', '')

        if not username or not password1:
            messages.error(request, 'Vui lòng điền đầy đủ thông tin.')
        elif password1 != password2:
            messages.error(request, 'Mật khẩu xác nhận không khớp.')
        elif len(password1) < 8:
            messages.error(request, 'Mật khẩu phải có ít nhất 8 ký tự.')
        elif User.objects.filter(username=username).exists():
            messages.error(request, 'Tên đăng nhập đã tồn tại.')
        else:
            user = User.objects.create_user(username=username, email=email, password=password1)

            # Gán vào Group 'user' (role mặc định — tạo group này nếu chưa có)
            user_group, _ = Group.objects.get_or_create(name='user')
            user.groups.add(user_group)

            login(request, user)
            messages.success(request, f'Chào mừng {username}!')
            return redirect('/')

    return render(request, 'accounts/register.html')


def login_view(request):
    if request.user.is_authenticated:
        return redirect('/')

    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect(request.GET.get('next', '/'))
        else:
            messages.error(request, 'Tên đăng nhập hoặc mật khẩu không đúng.')

    return render(request, 'accounts/login.html')


def logout_view(request):
    logout(request)
    return redirect('/')


@login_required
def profile_view(request):
    profile, _ = UserProfile.objects.get_or_create(  
        user=request.user,
        defaults={'role': 'admin' if request.user.is_superuser else 'user'}
    )

    if request.method == 'POST':
        profile.phone   = request.POST.get('phone', '').strip()
        profile.address = request.POST.get('address', '').strip()
        if request.FILES.get('avatar'):
            profile.avatar = request.FILES['avatar']
        profile.save()

        # Cập nhật email
        email = request.POST.get('email', '').strip()
        if email:
            request.user.email = email
            request.user.save()

        messages.success(request, 'Cập nhật thông tin thành công!')
        return redirect('accounts:profile')

    return render(request, 'accounts/profile.html', {'profile': profile})