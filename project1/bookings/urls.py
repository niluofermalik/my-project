


from django.urls import path
from .views import book_service, cancel_booking, booking_history , payment_success

urlpatterns = [
    path('book/', book_service, name='book_service'),
    path('cancel/<int:pk>/', cancel_booking, name='cancel_booking'),
    path('history/', booking_history, name='booking_history'),
    path('payment-success/', payment_success, name='payment_success')
]