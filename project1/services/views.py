from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from .models import Service
from .serializers import ServiceSerializer

# GET all services (role info included)
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def services_list(request):
    # services = Service.objects.all()
    category = request.GET.get('category')
    search = request.GET.get('search')

    services = Service.objects.all()

    # Category filter
    if category:
        services = services.filter(category__icontains=category)

    # Search filter
    if search:
        services = services.filter(name__icontains=search)
    serializer = ServiceSerializer(services, many=True)

    # Add user info in response
    user_info = {
        "username": request.user.username,
        "is_staff": request.user.is_staff,
        "is_superuser": request.user.is_superuser
    }

    return Response({
        "user": user_info,
        "services": serializer.data
    })

# POST add service (admin only)
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def service_create(request):
    if not request.user.is_staff:
        return Response({"error":"Only admin can add services"}, status=status.HTTP_403_FORBIDDEN)
    
    serializer = ServiceSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# PUT update service (admin only)
@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def service_update(request, pk):
    if not request.user.is_staff:
        return Response({"error":"Only admin can update services"}, status=status.HTTP_403_FORBIDDEN)

    try:
        service = Service.objects.get(id=pk)
    except Service.DoesNotExist:
        return Response({"error":"Service not found"}, status=status.HTTP_404_NOT_FOUND)

    serializer = ServiceSerializer(service, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# DELETE service (admin only)
@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def service_delete(request, pk):
    if not request.user.is_staff:
        return Response({"error":"Only admin can delete services"}, status=status.HTTP_403_FORBIDDEN)
    
    try:
        service = Service.objects.get(id=pk)
    except Service.DoesNotExist:
        return Response({"error":"Service not found"}, status=status.HTTP_404_NOT_FOUND)
    
    service.delete()
    return Response({"message":"Service deleted successfully"}, status=status.HTTP_200_OK)