from django import forms
from .models import Product

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['product_name', 'price', 'type', 'image']  
        widgets = {
            'product_name': forms.TextInput(attrs={'class': 'input', 'placeholder': 'Product Name'}),
            'price': forms.NumberInput(attrs={'class': 'input', 'placeholder': 'Price'}),
            'type': forms.Select(attrs={'class': 'input'}),
            'image': forms.ClearableFileInput(attrs={'class': 'input'}),
        }