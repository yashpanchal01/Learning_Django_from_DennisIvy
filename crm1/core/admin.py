from django.contrib import admin

# Register your models here.
from .models import * #imports all of our models

admin.site.register(Customer)
admin.site.register(Product)
admin.site.register(Order)
admin.site.register(Tag)