from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate
from .serializers import RegisterSerializer
from rest_framework import status


@api_view(['POST'])
@permission_classes([AllowAny])
def register_user(request):

    serializer = RegisterSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(
            {"message": "Registered Successfully"},
            status=status.HTTP_201_CREATED
        )

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


@api_view(['POST'])
@permission_classes([AllowAny])
def login_user(request):

    username = request.data.get('username')
    password = request.data.get('password')

    # Validation
    if not username or not password:
        return Response(
            {"error": "Username and Password required"},
            status=status.HTTP_400_BAD_REQUEST
        )

    user = authenticate(
        username=username,
        password=password,
    )

    if user:
        refresh = RefreshToken.for_user(user)

        return Response({
            "access": str(refresh.access_token),
            "refresh": str(refresh),
            "role": user.role,
            "message": "Login Successful"
        }, status=status.HTTP_200_OK)

    return Response(
        {"error": "Invalid credentials"},
        status=status.HTTP_401_UNAUTHORIZED
    )


@api_view(['POST'])
def logout_user(request):

    refresh_token = request.data.get("refresh")

    if not refresh_token:
        return Response(
            {"error": "Refresh token required"},
            status=status.HTTP_400_BAD_REQUEST
        )

    try:
        token = RefreshToken(refresh_token)
        token.blacklist()

        return Response(
            {"message": "Logout successful"},
            status=status.HTTP_200_OK
        )

    except Exception as e:
        return Response(
            {"error": "Invalid token"},
            status=status.HTTP_400_BAD_REQUEST
        )


# from rest_framework.decorators import api_view, permission_classes
# from rest_framework.permissions import AllowAny, IsAuthenticated
# from rest_framework.response import Response
# from rest_framework import status
# from rest_framework_simplejwt.tokens import RefreshToken, TokenError
# from django.contrib.auth import authenticate
# from .serializers import RegisterSerializer


# # ---------------- Register User ----------------
# @api_view(['POST'])
# @permission_classes([AllowAny])
# def register_user(request):
#     serializer = RegisterSerializer(data=request.data)
#     if serializer.is_valid():
#         user = serializer.save()
#         return Response(
#             {"message": "Registered Successfully", "role": user.role},
#             status=status.HTTP_201_CREATED
#         )
#     return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# # ---------------- Login User ----------------
# @api_view(['POST'])
# @permission_classes([AllowAny])
# def login_user(request):
#     username = request.data.get('username')
#     password = request.data.get('password')

#     if not username or not password:
#         return Response(
#             {"error": "Username and Password required"},
#             status=status.HTTP_400_BAD_REQUEST
#         )

#     user = authenticate(username=username, password=password)

#     if user:
#         if not user.is_active:
#             return Response({"error": "User is inactive"}, status=status.HTTP_400_BAD_REQUEST)

#         refresh = RefreshToken.for_user(user)
#         return Response({
#             "access": str(refresh.access_token),
#             "refresh": str(refresh),
#             "role": getattr(user, 'role', 'customer'),
#             "message": "Login Successful"
#         }, status=status.HTTP_200_OK)

#     return Response({"error": "Invalid credentials"}, status=status.HTTP_401_UNAUTHORIZED)


# # ---------------- Logout User ----------------
# @api_view(['POST'])
# @permission_classes([IsAuthenticated])
# def logout_user(request):
#     refresh_token = request.data.get("refresh")

#     if not refresh_token:
#         return Response({"error": "Refresh token required"}, status=status.HTTP_400_BAD_REQUEST)

#     try:
#         token = RefreshToken(refresh_token)
#         token.blacklist()
#         return Response({"message": "Logout successful"}, status=status.HTTP_200_OK)
#     except TokenError:
#         return Response({"error": "Invalid or already blacklisted token"}, status=status.HTTP_400_BAD_REQUEST)