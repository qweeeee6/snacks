from django.contrib import admin
from .models import Order, OrderItem

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    raw_id_fields = ['product']

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'status', 'paid', 'created_at', 'updated_at')
    list_filter = ('status', 'paid', 'created_at')
    search_fields = ('id', 'user__username', 'first_name', 'last_name', 'email')
    inlines = [OrderItemInline]
