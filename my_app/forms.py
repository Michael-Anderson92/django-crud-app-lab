from django import forms
from .models import RetroItem

class RetroItemForm(forms.ModelForm):
    class Meta:
        model = RetroItem
        fields = ['name', 'description', 'price', 'location', 'availability', 'category']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4, 'cols': 40}),
            'availability': forms.Select(choices=(("A", "Available"), ("N", "Not Available"))),
            'category': forms.Select(choices=(("F", "Furniture"), ("E", "Electronics"), ("C", "Clothing"), ("T", "Toys"))),
        }

from django import forms
from .models import RetroItemReview

class RetroItemReviewForm(forms.ModelForm):
    class Meta:
        model = RetroItemReview
        fields = ['retro_item', 'rating', 'comment']
