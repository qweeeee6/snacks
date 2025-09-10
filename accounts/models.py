# accounts/models.py
from django.contrib.auth import get_user_model
from django.db import models
from django.contrib.auth.models import User, AbstractUser
from django.db.models.signals import post_save
from django.dispatch import receiver

class User(AbstractUser):
    """自定义用户模型"""
    phone = models.CharField(max_length=20, blank=True, verbose_name="电话号码")
    address = models.CharField(max_length=255, blank=True, verbose_name="地址")

    # 用户类型：普通用户或商户
    USER_TYPE_CHOICES = (
        ('customer', '普通用户'),
        ('merchant', '商户'),
    )
    user_type = models.CharField(max_length=10, choices=USER_TYPE_CHOICES, default='customer', verbose_name="用户类型")

    def __str__(self):
        return self.username

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=20, blank=True)
    address = models.CharField(max_length=255, blank=True)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)
    is_merchant = models.BooleanField(default=False)
    bio = models.TextField(blank=True, verbose_name="个人简介")


def __str__(self):
        return self.user.username




@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        UserProfile.objects.create(user=instance)


@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    instance.userprofile.save()


class MerchantApplication(models.Model):
    STATUS_CHOICES = (
        ('pending', '待审核'),
        ('approved', '已批准'),
        ('rejected', '已拒绝'),
    )

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    shop_name = models.CharField(max_length=100)
    shop_description = models.TextField()
    contact_phone = models.CharField(max_length=20)
    contact_email = models.EmailField()
    id_card = models.ImageField(upload_to='id_cards/')
    bank_account = models.CharField(max_length=50)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')
    applied_at = models.DateTimeField(auto_now_add=True)  # 添加这个字段
    is_approved = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.user.username} - {self.shop_name}"


