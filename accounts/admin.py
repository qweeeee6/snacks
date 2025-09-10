# accounts/admin.py
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, UserProfile, MerchantApplication

@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ('username', 'email', 'first_name', 'last_name', 'user_type', 'is_staff')
    list_filter = ('user_type', 'is_staff', 'is_superuser', 'is_active')
    fieldsets = BaseUserAdmin.fieldsets + (
        ('额外信息', {'fields': ('phone', 'address', 'user_type')}),
    )

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'bio')
    search_fields = ('user__username', 'bio')

@admin.register(MerchantApplication)
class MerchantApplicationAdmin(admin.ModelAdmin):
    list_display = ('user', 'shop_name', 'applied_at', 'is_approved')
    list_filter = ('is_approved', 'applied_at')
    search_fields = ('user__username', 'shop_name')
    actions = ['approve_applications']

    def approve_applications(self, request, queryset):
        queryset.update(is_approved=True)
    approve_applications.short_description = "Approve selected applications"


