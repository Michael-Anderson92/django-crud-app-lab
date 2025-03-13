from django.urls import path
# import all the functions in views file
# as methods on a views object
from my_app import views

urlpatterns = [
    # localhost:8000, 
    # in the views folder we have home function
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('items/', views.item_index, name='items-index'),
    path('items/', views.item_index, name='item-index'),
    path('items/<int:item_id>/', views.item_detail, name='items-detail'),
    path('items/<int:pk>/edit/', views.EditListing.as_view(), name='items-edit'),
    path('items/<int:pk>/delete/', views.DeleteListing.as_view(), name='items-delete'),
    # item_id is the name of our param
    path('items/<int:item_id>/', views.item_detail, name='items-detail'),
    # path('items/create/', views.ItemCreate.as_view(), name='item-create'),
    path('items/newlisting/', views.NewListing.as_view(), name='new-listing'),

    # CBV expect the params name to be pk (primary key)
    # path('items/<int:pk>/update/', views.ItemUpdate.as_view(), name='item-update'),
    # path('items/<int:pk>/delete/', views.ItemDelete.as_view(), name='item-delete'),
]
