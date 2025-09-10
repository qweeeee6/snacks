from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from cart.cart import Cart
from .models import Order, OrderItem
from .forms import OrderCreateForm


@login_required
def order_create_view(request):
    cart = Cart(request)
    if not cart:
        messages.error(request, '您的购物车是空的')
        return redirect('cart:cart_detail')

    if request.method == 'POST':
        form = OrderCreateForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            order.user = request.user
            order.save()

            for item in cart:
                OrderItem.objects.create(
                    order=order,
                    product=item['product'],
                    price=item['price'],
                    quantity=item['quantity']
                )

            # 清空购物车
            cart.clear()
            messages.success(request, '订单已创建')
            return redirect('orders:order_detail', order_id=order.id)
    else:
        form = OrderCreateForm()

    return render(request, 'orders/order_create.html', {'form': form, 'cart': cart})


@login_required
def order_detail_view(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return render(request, 'orders/order_detail.html', {'order': order})


@login_required
def order_list_view(request):
    orders = Order.objects.filter(user=request.user)
    return render(request, 'orders/order_list.html', {'orders': orders})


@login_required
def cancel_order_view(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)

    if order.status == 'pending':
        order.status = 'cancelled'
        order.save()
        messages.success(request, '订单已取消')
    else:
        messages.error(request, '无法取消此订单')

    return redirect('orders:order_detail', order_id=order.id)


def order_summary_view(request, order_id):
    order = get_object_or_404(Order, id=order_id)

    # 检查订单是否已完成支付
    if order.status == 'completed':
        messages.success(request, '该订单已完成支付')
        return render(request, 'payments/order_completed.html', {'order': order})

    # 检查订单是否可支付
    if order.status != 'pending':
        messages.warning(request, '该订单无法支付')
        return redirect('orders:order_summary', order_id=order.id)

    return render(request, 'payments/order_summary.html', {'order': order})