# payments/services.py
import requests
from django.conf import settings


class AlipayService:
    def __init__(self):
        self.app_id = settings.ALIPAY_APPID
        self.private_key_path = settings.ALIPAY_PRIVATE_KEY_PATH
        self.public_key_path = settings.ALIPAY_PUBLIC_KEY_PATH
        self.sign_type = settings.ALIPAY_SIGN_TYPE
        self.charset = settings.ALIPAY_CHARSET
        self.gateway_url = settings.ALIPAY_GATEWAY_URL

    def generate_sign(self, params):
        # 这里需要实现签名生成逻辑
        pass

    def create_payment(self, order):
        # 构建 POST 数据
        data = {
            'app_id': self.app_id,
            'method': 'alipay.trade.page.pay',
            'format': 'JSON',
            'charset': self.charset,
            'sign_type': self.sign_type,
            'timestamp': '2023-07-20 16:00:00',
            'version': '1.0',
            'biz_content': {
                'subject': f'Order #{order.id}',
                'out_trade_no': str(order.id),
                'total_amount': str(order.total_amount),
                'currency': 'CNY',
                'product_code': 'FAST_INSTANT_PAY',
                'timeout_express': '1m',
                'extend_params': {
                    'hb_fulfillment': {
                        'type': 'NO_FULFILLMENT'
                    }
                }
            }
        }

        # 生成签名
        sign = self.generate_sign(data)
        data['sign'] = sign

        # 发送请求
        response = requests.post(self.gateway_url, json=data)
        return response.json()
