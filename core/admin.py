from django.contrib import admin
from .models import Product

# Register your models here.

admin.site.register(Product)

from .models import Product, ContactMessage

admin.site.register(ContactMessage)
