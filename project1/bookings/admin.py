from django.contrib import admin
from .models import Booking


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'user',
        'service',
        'city',
        'total_price',
        'status',
        'payment_status',
        'created_at'
    )

    list_filter = (
        'status',
        'payment_status',
        'city'
    )

    search_fields = (
        'user__username',
        'service__name',
        'city'
    )

    ordering = ('-created_at',)