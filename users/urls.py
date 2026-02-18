# payments/urls.py
from django.urls import path
from .views import *
app_name="users"
urlpatterns = [
    path('initiate-payment/', initiate_payment, name='initiate-payment'),
    path('initiate_withdraw/', initiate_withdraw, name='initiate_withdraw'),
    path('changePassword',changePassword,name="changePassword"),
    path('transferTobank/<int:id>',transferTobank,name="transferTobank"),
path('select_not_method/',select_not_method,name="select_not_method"),
    path('proccessing_payments/',proccessing_payments,name="proccessing_payments"),
]
