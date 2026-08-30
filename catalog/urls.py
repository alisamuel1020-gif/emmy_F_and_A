from django.urls import path
from . import views

app_name = 'catalog'

urlpatterns = [
    path('', views.home, name='home'),
    path('agric/', views.agric, name='agric'),
    path('fashion/', views.fashion, name='fashion'),
]
