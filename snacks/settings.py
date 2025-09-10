import os
from pathlib import Path

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = 'django-insecure-your-secret-key-here'

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True

ALLOWED_HOSTS = ['localhost', '127.0.0.1']

# Application definition
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'accounts',
    'products',
    'orders',
    'cart',
    'payments'
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'snacks.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
                'cart.context_processors.cart',
            ],
        },
    },
]

WSGI_APPLICATION = 'snacks.wsgi.application'

# Database
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# Password validation
AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]

# Internationalization
LANGUAGE_CODE = 'zh-hans'
TIME_ZONE = 'Asia/Shanghai'
USE_I18N = True
USE_TZ = True

# Static files (CSS, JavaScript, Images)
STATIC_URL = '/static/'
STATICFILES_DIRS = [
    BASE_DIR / 'static',
]

# Default primary key field type
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# 自定义用户模型
AUTH_USER_MODEL = 'accounts.User'
CART_SESSION_ID = 'cart'

# 登录和重定向URL
LOGIN_URL = 'accounts:login'
LOGIN_REDIRECT_URL = 'products:product_list'
LOGOUT_REDIRECT_URL = 'products:product_list'

# 媒体文件设置
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

handler404 = 'django.views.defaults.page_not_found'
handler500 = 'django.views.defaults.server_error'

ALIPAY_APPID = 'your_alipay_appid'
ALIPAY_PRIVATE_KEY_PATH ='''-----BEGIN PUBLIC KEY-----
MIIEvgIBADANBgkqhkiG9w0BAQEFAASCBKgwggSkAgEAAoIBAQCEUHT9GdhdfFv0qMIZmW+yEmKpOVtRTJRDdWI5sV7BIL5pExIuMmF4TVhOtt9ADFFddm9IAaABe+BN3rC8jQwtX8lmyXNA6rwt/9oC3LRB/KEPRM848psQ+DPHoEHEVsoHdUnwEIe3bujENHDLn9kknBCXSEZZbWMPtEMHSLTIHcGo8sEzB6p2U3P/iVs0vwT8kdBlXU/vi7ErOCA1Dj0aKaa7QzDPaGSMC9f/FARv7bcOVVgpDj9FCK9zN9Mh4bhjUEaZ7GGZDsphUSvVtvH12RsyDEby0L0iTjjw4PBKy4zmLNOZ2TW2Y+c4ZfBjnRyh94w7hNrtZQNqOrRBR+xHAgMBAAECggEAWnvzJUtRbc0nzY7C/mKxweNU2UlCK7zk/6T8wVuM4yITVSQXoMQPaAfsxhfFYLWLxxDBVUrXM2yVnmsWDjufAkCpKMPHL7PXcNWxL5fjJeUv95Mk61rttJMoRfJQR4barnMFV0jWpxkP0W3TXU05YBHiPrLMeUeXIRwzYn3UM60vze0SptQRefbVfRZEL2KuEdXUYThZirBkZrUw2B3pv3lCCebNQy0HJ7JCZ5wOEYu/HoVtFnZjjSLhgDo8amlicHFMwmQRBfZci5rTXC1WbkKZpQTU9noa3NIXGTeaszAftcNfj7De7Uxw4buFeuguw36r2rO/IYFVOXXNh61AEQKBgQD0qgzcxhAJhztk7IH5Osl+QFyB6zXpTqYxThR9ypqZqO/ozeXtyuX1vaRQgy3qYD+7gSp7n0s4WnsdZQ7F2Zg3JcPAza2o5b72wUlo4mrbv5xvWViiYhyh/nnJx1x1KvE/tN2OoaBzs5s1IRdlbwsMtVXe97QgP+6oMJBODijeKwKBgQCKcdRmHHsyaCEZL1yZLdeExG8fQX+LQl/1VJFdRTph2Wr+VDiVi2nkaXoUybdkF0cSVE6h16RgW3cVoWH5UiuGAVWoZyBqwSNrMt3IyEVActjE49lL35dpqcJWz2mcurBNRfJT5/aBtE4JDKVbrjNkv86cbfXwJWZqbRFS2bZ4VQKBgQCUawPaeZwI66wwEPjXg73vhIOZnGHb4gYXKtJrbJhUVpMSmrS8h7TwWdZvsOQNpc2DpVtsGrm6ucitkDxh8RnRemtBboPGTXiGn8I0igVgwN/Y/E40U2gjLQgcS3/e4+ntR36Po6R+C5o/pI9YzP/a+bXZyFHQrnfMN4mSkCxieQKBgFH+RIsNRzF9VkzyLedSrRemtyFNy1oQv4Auy8DvpToaaDGkc7at0NNEXNc++GxBFQiYAdH8QxAGW6rl336n2bsNw0tveFWBeZadk5i8c7dNzXAeea1kCOq9bam4QZZfQtchG/nxoZ8DyEu3v59itnFu39DplwTZQaS6X84vvs/ZAoGBAOgMOLK45b2yTSYAAsqXUiLK21SZiIaDFI5c0vF1JVvrP4JwQf07B5S7c0SlLHYrXDeSRhAHo3mgyi3rjJmQSWwrbzaFF2NlhOIUel64cyNM/SaMfN+XLgyObfKW8riN8hf9zbRj0k2+gioRSkOwrGP+bz5a1MQHEMv2TbTdLwG8
-----END PUBLIC KEY-----'''
ALIPAY_PUBLIC_KEY_PATH = '''-----BEGIN PUBLIC KEY-----
MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAkRf9AhCQpNPuvo33yYNJrE5zvm7LTj84LZVFRnwp8bC+ogDnzCnWjZ1Xyfy+3h43KztjXprtl8DMWSRHw/X9Rp1WLp3ZkMxkWR/MJ7icedLdlKJxQ5KDuvid2T9bjf5CGHdErZBZPmcvldcatazIsb35CE/itP2Ms38ZYLBw5n5gWejzbrd8KdFhpL5Zgr+2h6orHCRI5FFc7wJRw96M0+QVqj018fsHV1kg+XGU2g26/yi34w3OlkjNKwDtmdK9bvMlcFXAUiCOTR6TityAVXcAtAZZs2vc8nbUJaHFXxa5IW2RhvO/iUuPPZNQ7ZtBWx97DIpLk2xstokJ4m8xmQIDAQAB
-----END PUBLIC KEY-----'''
ALIPAY_SIGN_TYPE = 'RSA2'
ALIPAY_CHARSET = 'UTF-8'
ALIPAY_GATEWAY_URL = 'https://openapi.alipaydev.com/gateway.do'
