# payments/urls.py
from django.urls import path
from .views import create_checkout_session, payment_success

app_name = 'payments'

urlpatterns = [
    path('checkout/<slug:course_slug>/', create_checkout_session, name='checkout'),
    path('success/', payment_success, name='success'),
]