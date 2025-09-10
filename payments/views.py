# payments/views.py
from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.urls import reverse
from django.views.decorators.csrf import csrf_exempt

from orders.models import Order
from .models import Payment
from .services import AlipayService


def create_payment_view(request, order_id):
    order = get_object_or_404(Order, id=order_id)

    # 检查订单是否已有支付记录
    if hasattr(order, 'payment') and order.payment.is_successful:
        messages.warning(request, '该订单已完成支付')
        return redirect('orders:order_summary', order_id=order.id)

    # 创建支付服务
    alipay_service = AlipayService()
    payment_request = alipay_service.create_payment(order)

    # 重定向到支付宝支付页面
    return redirect(payment_request['body'])


@csrf_exempt
def alipay_callback(request):
    # 验证支付宝回调
    alipay_service = AlipayService()
    result = alipay_service.client.execute(request.body.decode())

    # 解析结果
    trade_status = result.get('trade_status')
    out_trade_no = result.get('out_trade_no')

    if trade_status == 'TRADE_SUCCESS':
        # 更新支付记录
        payment = Payment.objects.get(id=out_trade_no)
        payment.status = 'succeeded'
        payment.transaction_id = result.get('trade_no')
        payment.save()

        # 更新订单状态
        order = payment.order
        order.status = 'completed'
        order.save()

        return HttpResponse('success')

    return HttpResponse('fail')


