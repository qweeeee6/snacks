from django.db import models
from django.contrib.auth import get_user_model
from django.utils.translation import gettext_lazy as _

User = get_user_model()


class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name=_('名称'))
    slug = models.SlugField(max_length=100, unique=True, verbose_name=_('URL别名'))
    description = models.TextField(blank=True, verbose_name=_('描述'))

    class Meta:
        verbose_name = _('类别')
        verbose_name_plural = _('类别')

    def __str__(self):
        return self.name


class Product(models.Model):
    name = models.CharField(max_length=200, verbose_name=_('名称'))
    slug = models.SlugField(max_length=200, unique=True, verbose_name=_('URL别名'))
    description = models.TextField(verbose_name=_('描述'))
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name=_('价格'))
    stock = models.PositiveIntegerField(default=0, verbose_name=_('库存'))
    available = models.BooleanField(default=True, verbose_name=_('是否可用'))
    created_at = models.DateTimeField(auto_now_add=True, verbose_name=_('创建时间'))
    updated_at = models.DateTimeField(auto_now=True, verbose_name=_('更新时间'))
    image = models.ImageField(upload_to='products/', blank=True, null=True, verbose_name=_('图片'))
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products', verbose_name=_('类别'))
    merchant = models.ForeignKey(User,null=True, on_delete=models.CASCADE, related_name='products', verbose_name=_('商户'))

    class Meta:
        verbose_name = _('产品')
        verbose_name_plural = _('产品')
        ordering = ('-created_at',)

    def __str__(self):
        return self.name


class Comment(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='comments', verbose_name=_('产品'))
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='comments', verbose_name=_('用户'))
    content = models.TextField(verbose_name=_('内容'))
    created_at = models.DateTimeField(auto_now_add=True, verbose_name=_('创建时间'))
    updated_at = models.DateTimeField(auto_now=True, verbose_name=_('更新时间'))
    active = models.BooleanField(default=True, verbose_name=_('是否显示'))

    class Meta:
        verbose_name = _('评论')
        verbose_name_plural = _('评论')
        ordering = ('-created_at',)

    def __str__(self):
        return f'{self.user.username} - {self.product.name}'


class Favorite(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='favorites', verbose_name=_('用户'))
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='favorites', verbose_name=_('产品'))
    created_at = models.DateTimeField(auto_now_add=True, verbose_name=_('创建时间'))

    class Meta:
        verbose_name = _('收藏')
        verbose_name_plural = _('收藏')
        unique_together = ('user', 'product')

    def __str__(self):
        return f'{self.user.username} - {self.product.name}'
