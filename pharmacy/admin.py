from django.contrib import admin

from django.contrib import admin
from .models import Product, Cart, CartItem, UserProfile  
admin.site.register(Product)
admin.site.register(Cart)
admin.site.register(CartItem)
admin.site.register(UserProfile)
admin.site.site_header = "Yass Pharmacy Admin"
admin.site.site_title = "Yass Admin Panel"
admin.site.index_title = "Bienvenue dans le tableau de bord"