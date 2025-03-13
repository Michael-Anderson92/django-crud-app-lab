from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from .models import RetroItem, RetroItemReview
from .forms import RetroItemForm, RetroItemReviewForm

# This file contains the view functions (controllers) in Django.

# View function to display details of a specific retro item.
# retro_item_id comes from the route path (that's our parameter).
# path('items/<int:item_id>/', views.item_detail, name='items-detail'),
def item_detail(request, item_id):
    # Use the RetroItem model to find the row that matches item_id in the params.
    retroitem = get_object_or_404(RetroItem, id=item_id)
    reviews = RetroItemReview.objects.filter(retro_item=retroitem)
    review_form = RetroItemReviewForm()

    if request.method == 'POST':
        review_form = RetroItemReviewForm(request.POST)
        if review_form.is_valid():
            review = review_form.save(commit=False)
            review.retro_item = retroitem
            review.user = request.user
            review.save()
            return redirect('items-detail', item_id=item_id)

    # Render the detail.html template inside the retroitems folder with the retroitem object and reviews.
    return render(request, 'retro_items/new_listing.html', {'retroitem': retroitem, 'reviews': reviews, 'review_form': review_form})

# View function to display a list of all retro items.
def item_index(request):
    # Use the RetroItem model to get all rows from the retro_items table.
    retroitems = RetroItem.objects.all()

    # Render the index.html template inside the retroitems folder with the list of retroitems.
    return render(request, 'retro_items/index.html', {'retroitems': retroitems})

# View function to render the home page.
def home(request):
    # Render the home.html template.
    return render(request, 'home.html')

# View function to render the about page.
def about(request):
    # Render the about.html template.
    return render(request, 'about.html')


class NewListing(CreateView):
    model = RetroItem
    fields = ['name', 'description', 'price', 'location', 'availability', 'category', 'picture']
    template_name = 'retro_items/new_listing.html'  # This matches the renamed template

from django.urls import reverse_lazy  # For redirecting after successful delete/update

# View for editing a RetroItem
class EditListing(UpdateView):
    model = RetroItem
    fields = ['name', 'description', 'price', 'location', 'availability', 'category', 'picture']
    template_name = 'retro_items/edit_listing.html'  # Custom template for editing
    success_url = reverse_lazy('item-index')  # Redirect to the item index page after saving

# View for deleting a RetroItem
class DeleteListing(DeleteView):
    model = RetroItem
    template_name = 'retro_items/delete_listing.html'  # Custom template for confirmation
    success_url = reverse_lazy('item-index')  # Redirect to the item index page after deletion
