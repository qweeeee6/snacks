from django.urls import path
from . import views

app_name = 'payments'

urlpatterns = [
    path('pay/<int:order_id>/', views.create_payment_view, name='order_summary'),
    path('alipay/callback/', views.alipay_callback, name='order_completed'),
]
