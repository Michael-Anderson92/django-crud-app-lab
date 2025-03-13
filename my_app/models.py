from django.db import models
from django.urls import reverse
from django.contrib.auth.models import User
from django import forms  # Import forms module

# Define your retro item categories
RETRO_ITEM_CATEGORIES = (
    ("Fu", "Furniture"),
    ("El", "Electronics"),
    ("Cl", "Clothing"),
    ("To", "Toys"),
    ("Ve", "Vehicles"),
    ("Vi", "Video Games"),
    ("Ot", "Other"),
)

# Create your models here
class RetroItem(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(max_length=250)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    location = models.CharField(max_length=100)
    availability = models.CharField(max_length=1, choices=(("A", "Available"), ("N", "Not Available")), default="A")
    category = models.CharField(max_length=9, choices=RETRO_ITEM_CATEGORIES, default="To")  # Default set to "Toys"
    picture = models.ImageField(upload_to='images/', blank=True)

    def get_absolute_url(self):
        # Define the URL to redirect to the detail view of the RetroItem
        return reverse('items-detail', kwargs={'item_id': self.id})

    def __str__(self):
        return self.name


class RetroItemReview(models.Model):
    retro_item = models.ForeignKey(RetroItem, on_delete=models.CASCADE, related_name='reviews')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    rating = models.IntegerField(choices=[(i, str(i)) for i in range(1, 6)], default=5)
    comment = models.TextField(max_length=500, blank=True)

    def __str__(self):
        return f"{self.retro_item.name} review by {self.user.username}"


class RetroItemForm(forms.ModelForm):
    class Meta:
        model = RetroItem
        fields = ['name', 'description', 'price', 'location', 'availability', 'category', 'picture']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4, 'cols': 40}),
            'availability': forms.Select(choices=RetroItem._meta.get_field('availability').choices),
            'category': forms.Select(choices=RETRO_ITEM_CATEGORIES),
        }
