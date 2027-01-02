from django.shortcuts import render
from .models import Product

def index(request):
    products = list(Product.objects.all())
    product_slides = [products[index:index + 4] for index in range(0, len(products), 4)]

    params = {'product_slides': product_slides}
    return render(request, "shop/index.html", params)

def about(request):
    return render(request, "shop/about.html")

def contact(request):
    return render(request, "shop/contact.html")

def tracker(request):
    return render(request, "shop/tracker.html")

def search(request):
    return render(request, "shop/search.html")

def productView(request):
    return render(request, "shop/productView.html")

def checkout(request):  
    return render(request, "shop/checkout.html")
