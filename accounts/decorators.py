# accounts/decorators.py
from django.core.exceptions import PermissionDenied
from functools import wraps

def role_required(*roles):
    """Dùng: @role_required('admin') hoặc @role_required('staff', 'admin')"""
    def decorator(view_func):
        @wraps(view_func)
        def wrapper(request, *args, **kwargs):
            if not request.user.is_authenticated:
                from django.contrib.auth.views import redirect_to_login
                return redirect_to_login(request.get_full_path())
            if not hasattr(request.user, 'profile'):
                raise PermissionDenied
            if request.user.profile.role not in roles:
                raise PermissionDenied   # → hiện trang 403
            return view_func(request, *args, **kwargs)
        return wrapper
    return decorator