from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import RedirectView

admin.site.site_header = "Cha Kobo Matcha Admin"
admin.site.site_title = "Cha Kobo"
admin.site.index_title = "Quản trị hệ thống"

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('main.urls')),
    path('about/', include('about.urls')),
    path('products/', include('product.urls')),
    path('menu/', include('menu.urls')),
    path('brand-story/', RedirectView.as_view(pattern_name='about:about', permanent=True)),
    path('contact/', include('contact.urls')),
    path('news/', include('news.urls')),
    path('policy/', include('policy.urls')),
    path('cart/', include('cart.urls')),
    path('accounts/', include('accounts.urls')),
] + static(settings.STATIC_URL, document_root=settings.BASE_DIR / 'static') \
  + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)