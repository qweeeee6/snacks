from django.db import models
from django.contrib.auth import get_user_model
from django.utils.translation import gettext_lazy as _
from products.models import Product

User = get_user_model()


class Order(models.Model):
    STATUS_CHOICES = (
        ('pending', _('待处理')),
        ('processing', _('处理中')),
        ('shipped', _('已发货')),
        ('delivered', _('已送达')),
        ('cancelled', _('已取消')),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='orders', verbose_name=_('用户'))
    first_name = models.CharField(max_length=50, verbose_name=_('名字'))
    last_name = models.CharField(max_length=50, verbose_name=_('姓氏'))
    email = models.EmailField(verbose_name=_('邮箱'))
    address = models.CharField(max_length=250, verbose_name=_('地址'))
    postal_code = models.CharField(max_length=20, verbose_name=_('邮政编码'))
    city = models.CharField(max_length=100, verbose_name=_('城市'))
    created_at = models.DateTimeField(auto_now_add=True, verbose_name=_('创建时间'))
    updated_at = models.DateTimeField(auto_now=True, verbose_name=_('更新时间'))
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending', verbose_name=_('状态'))
    paid = models.BooleanField(default=False, verbose_name=_('是否支付'))
    deletable = models.BooleanField(default=False)

    class Meta:
        verbose_name = _('订单')
        verbose_name_plural = _('订单')
        ordering = ('-created_at',)

    def __str__(self):
        return f'Order {self.id}'

    def mark_as_deletable(self):
        """标记订单为可删除"""
        if self.status == 'cancelled':
            self.deletable = True
            self.save()

    def get_total_cost(self):
        return sum(item.get_cost() for item in self.items.all())


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items', verbose_name=_('订单'))
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='order_items', verbose_name=_('产品'))
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name=_('价格'))
    quantity = models.PositiveIntegerField(default=1, verbose_name=_('数量'))

    class Meta:
        verbose_name = _('订单项')
        verbose_name_plural = _('订单项')

    def __str__(self):
        return str(self.id)

    def get_cost(self):
        return self.price * self.quantity
