from django.urls import path
from . import views
app_name = 'cart'
urlpatterns = [
    path('', views.cart_detail, name='detail'),
    path('add/', views.cart_add, name='add'),
    path('update/', views.cart_update, name='update'),
    path('remove/', views.cart_remove, name='remove'),
    path('count/', views.cart_count, name='count'),
    path('checkout/', views.checkout, name='checkout'),
    path('success/<int:pk>/', views.order_success, name='order_success'),
    path('orders/', views.order_history, name='order_history'),
    path('orders/<int:pk>/', views.order_detail, name='order_detail'),
]
