from django.urls import path
from . import views
app_name = 'policy'
urlpatterns = [
    path('<str:page_type>/', views.page, name='page'),
]
