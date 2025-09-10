from django.urls import path
from . import views

app_name = 'products'

urlpatterns = [
    path('', views.product_list_view, name='product_list'),
    path('category/<slug:category_slug>/', views.product_list_view, name='product_list_by_category'),
    path('product/<int:product_id>/<slug:product_slug>/', views.product_detail_view, name='product_detail'),
    path('add-product/', views.add_product_view, name='add_product'),
    path('edit-product/<int:product_id>/<slug:product_slug>/', views.edit_product_view, name='edit_product'),
    path('favorite/<int:product_id>/', views.favorite_product_view, name='favorite_product'),
    path('favorites/', views.favorites_list_view, name='favorites_list'),
    path('favorite/<int:product_id>/remove/', views.favorite_remove, name='favorite_remove'),
    path('add-product/', views.add_product_view, name='add_product'),
    path('my-products/', views.my_products_view, name='my_products'),
    path('delete-product/<int:pk>/', views.delete_product_view, name='delete_product'),
]
