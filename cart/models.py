from django.db import models

# Create your models here.
from django.db import models
from django.conf import settings
from products.models import Product


class CartItem(models.Model):
    """购物车项目模型"""
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='cart_items',
                             verbose_name="用户")
    product = models.ForeignKey(Product, on_delete=models.CASCADE, verbose_name="产品")
    quantity = models.PositiveIntegerField(default=1, verbose_name="数量")
    added_at = models.DateTimeField(auto_now_add=True, verbose_name="添加时间")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="更新时间")

    class Meta:
        verbose_name = "购物车项目"
        verbose_name_plural = "购物车项目"
        unique_together = ('user', 'product')  # 确保同一产品在购物车中只有一条记录

    def __str__(self):
        return f"{self.quantity} x {self.product.name}"

    @property
    def total_price(self):
        """计算小计"""
        return self.quantity * self.product.price
