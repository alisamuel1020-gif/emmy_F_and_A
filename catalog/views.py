from django.shortcuts import render
from .models import Product


def home(request):
    context = {
        'agric_preview': Product.objects.filter(
            category=Product.Category.AGRIC, is_available=True
        )[:3],
        'fashion_preview': Product.objects.filter(
            category=Product.Category.FASHION, is_available=True
        )[:3],
    }
    return render(request, 'catalog/home.html', context)


def agric(request):
    context = {
        'products': Product.objects.filter(
            category=Product.Category.AGRIC, is_available=True
        ),
        'category_name': 'Agric',
        'category_key': 'agric',
    }
    return render(request, 'catalog/category.html', context)


def fashion(request):
    context = {
        'products': Product.objects.filter(
            category=Product.Category.FASHION, is_available=True
        ),
        'category_name': 'Fashion',
        'category_key': 'fashion',
    }
    return render(request, 'catalog/category.html', context)
