from django.contrib import admin
from .models import RetroItem, RetroItemReview

# Register your models here.
admin.site.register(RetroItem)
admin.site.register(RetroItemReview)
# Compare this snippet from my_app/views.py: