from django.urls import path
from . import views

app_name = 'orders'

urlpatterns = [
    path('create/', views.order_create_view, name='order_create'),
    path('<int:order_id>/', views.order_detail_view, name='order_detail'),
    path('my-orders/', views.order_list_view, name='order_list'),
    path('cancel/<int:order_id>/', views.cancel_order_view, name='cancel_order'),
]
