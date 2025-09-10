from django.core.paginator import Paginator
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Product,Category,Favorite
from .forms import ProductForm, CommentForm
from xpinyin import Pinyin


def product_list_view(request, category_slug=None):
    category = None
    categories = Category.objects.all()
    products = Product.objects.filter(available=True)

    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        products = products.filter(category=category)

    # 搜索功能
    query = request.GET.get('q')
    if query:
        products = products.filter(
            Q(name__icontains=query) |
            Q(description__icontains=query)
        )

    # 分页设置 - 每页显示 12 个产品
    paginator = Paginator(products, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'category': category,
        'categories': categories,
        'products': page_obj,
        'page_obj': page_obj,
        'query': query,
    }
    return render(request, 'products/product_list.html', context)


def product_detail_view(request, product_id, product_slug):
    product = get_object_or_404(Product, id=product_id, slug=product_slug, available=True)
    comments = product.comments.filter(active=True)

    # 评论表单处理
    if request.method == 'POST':
        comment_form = CommentForm(data=request.POST)
        if comment_form.is_valid():
            new_comment = comment_form.save(commit=False)
            new_comment.product = product
            new_comment.user = request.user
            new_comment.save()
            messages.success(request, '评论已发布')
            return redirect('products:product_detail', product_id=product.id, product_slug=product.slug)
    else:
        comment_form = CommentForm()

    # 检查是否已收藏
    is_favorite = False
    if request.user.is_authenticated:
        is_favorite = Favorite.objects.filter(user=request.user, product=product).exists()

    context = {
        'product': product,
        'comments': comments,
        'comment_form': comment_form,
        'is_favorite': is_favorite,
    }
    return render(request, 'products/product_detail.html', context)


@login_required
def add_product_view(request):
    p = Pinyin()

    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save()
            product.merchant = request.user
            product.available = True
            product.save()
            messages.success(request, f'产品 "{product.name}" 已成功添加！')
            return redirect('products:product_list')
        else:
            messages.error(request, '表单验证失败，请检查输入内容')
    else:
        form = ProductForm()

    return render(request, 'products/add_product.html', {'form': form})


@login_required
def edit_product_view(request, product_id, product_slug):
    product = get_object_or_404(Product, id=product_id, slug=product_slug, merchant=request.user)

    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, '产品已更新')
            return redirect('products:product_detail', product_id=product.id, product_slug=product.slug)
    else:
        form = ProductForm(instance=product)
    return render(request, 'products/edit_product.html', {'form': form, 'product': product})


@login_required
def favorite_product_view(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    favorite, created = Favorite.objects.get_or_create(user=request.user, product=product)

    if created:
        messages.success(request, '已添加到收藏')
    else:
        favorite.delete()
        messages.success(request, '已从收藏中移除')

    return redirect('products:product_detail', product_id=product.id, product_slug=product.slug)


@login_required
def favorites_list_view(request):
    favorites = Favorite.objects.filter(user=request.user)
    context = {
        'favorites': favorites,
    }
    return render(request, 'products/favorites.html', context)

def favorite_remove(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    favorite = get_object_or_404(Favorite, user=request.user, product=product)
    favorite.delete()
    messages.success(request, f"'{product.name}' 已从收藏中移除")
    return redirect('products:favorites_list')


def my_products_view(request):
    # 获取当前用户的商品
    merchant = request.user

    # 获取所有属于该商家的商品
    products = Product.objects.filter(merchant=merchant).order_by('-created_at')

    # 分页
    paginator = Paginator(products, 12)  # 每页显示12个商品
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'products/my_products.html', {
        'products': page_obj,
        'page_obj': page_obj
    })


def delete_product_view(request, pk):
    """删除商品"""
    product = get_object_or_404(Product, pk=pk)

    if product.merchant != request.user:
        messages.error(request, '您无权操作此商品！')
        return redirect('products:my_products')

    product.delete()
    messages.success(request, '商品已删除！')
    return redirect('products:my_products')