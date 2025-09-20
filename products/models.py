from django.db import models


class Product(models.Model):

    FLAVOR_CHOICES = [
    ('sweet', 'Sweet'),
    ('savory', 'Savory'),
    ]


    product_name = models.CharField(max_length= 40)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    type = models.CharField(max_length=10, choices=FLAVOR_CHOICES)
    image = models.ImageField(upload_to='products/', blank=True, null=True)

