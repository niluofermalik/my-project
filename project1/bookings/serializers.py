from rest_framework import serializers
from .models import Booking

class BookingSerializer(serializers.ModelSerializer):

    class Meta:
        model = Booking
        fields = '__all__'
        read_only_fields = [
            'user',
            'total_price',
            'payment_status',
            'razorpay_order_id'
        ]