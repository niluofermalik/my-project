import razorpay
from django.conf import settings
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from services.models import Service
from .models import Booking
from .serializers import BookingSerializer


# # Book Service
# @api_view(['POST'])
# @permission_classes([IsAuthenticated])
# def book_service(request):

#     service_id = request.data.get('service')

#     try:
#         service = Service.objects.get(id=service_id)
#     except Service.DoesNotExist:
#         return Response({"error": "Service not found"})

#     booking = Booking.objects.create(
#         user=request.user,
#         service=service,
#         address=request.data.get("address"),
#         city=request.data.get("city"),
#         pincode=request.data.get("pincode"),
#         total_price=service.price
#     )

#     client = razorpay.Client(
#         auth=(settings.RAZORPAY_KEY, settings.RAZORPAY_SECRET)
#     )

#     payment = client.order.create({
#         "amount": int(service.price * 100),
#         "currency": "INR",
#         "payment_capture": 1
#     })

#     booking.razorpay_order_id = payment['id']
#     booking.save()

#     return Response({
#         "message": "Booking created",
#         "order_id": payment['id'],
#         "amount": payment['amount']
#     })


# Cancel Booking


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def book_service(request):

    service_id = request.data.get('service')

    try:
        service = Service.objects.get(id=service_id)
    except Service.DoesNotExist:
        return Response({"error": "Service not found"})

    booking = Booking.objects.create(
        user=request.user,
        service=service,
        address=request.data.get("address"),
        city=request.data.get("city"),
        pincode=request.data.get("pincode"),
        total_price=service.price
    )

    try:
        client = razorpay.Client(
            auth=(settings.RAZORPAY_KEY, settings.RAZORPAY_SECRET)
        )

        payment = client.order.create({
            "amount": int(service.price * 100),
            "currency": "INR",
            "payment_capture": 1
        })

        booking.razorpay_order_id = payment['id']
        booking.save()

        return Response({
            "message": "Booking created",
            "order_id": payment['id'],
            "amount": payment['amount']
        })

    except Exception as e:
        return Response({
            "error": str(e)
        })
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def cancel_booking(request, pk):

    try:
        booking = Booking.objects.get(id=pk, user=request.user)
    except Booking.DoesNotExist:
        return Response({"error": "Booking not found"})

    if booking.status == "completed":
        return Response({"error": "Cannot cancel completed booking"})

    booking.status = "cancelled"
    booking.payment_status = "cancelled"
    booking.save()

    return Response({
        "message": "Booking cancelled successfully"
    })


# Booking History
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def booking_history(request):

    bookings = Booking.objects.filter(user=request.user)
    serializer = BookingSerializer(bookings, many=True)

    return Response(serializer.data)
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def payment_success(request):

    order_id = request.data.get("razorpay_order_id")
    payment_id = request.data.get("razorpay_payment_id")

    try:
        booking = Booking.objects.get(razorpay_order_id=order_id)
    except Booking.DoesNotExist:
        return Response({"error": "Booking not found"})

    booking.razorpay_payment_id = payment_id
    booking.payment_status = "paid"
    booking.status = "confirmed"

    booking.save()

    return Response({
        "message": "Payment successful"
    })