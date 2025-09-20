from django.shortcuts import render, redirect
from .models import Product
from .forms import ProductForm

def create_product(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES) 
        if form.is_valid():
            form.save()
            return redirect('menu')  
    else:
        form = ProductForm()
    return render(request, 'create_product.html', {'form': form})



def menu(request):
    products = Product.objects.all()
    return render(request, 'menu.html', {'products': products})
