from rest_framework import generics, status
from rest_framework.response import Response
from .serializers import RegisterSerializer, LoginSerializer
from rest_framework.permissions import AllowAny
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]

class EmailTokenObtainPairSerializer(TokenObtainPairSerializer):
    # Accept email as username
    username_field = 'email'
    def validate(self, attrs):
        # Map email -> username for authentication
        attrs = attrs.copy()
        email = attrs.get('email')
        if email and 'username' not in attrs:
            attrs['username'] = email
        return super().validate(attrs)

class LoginView(TokenObtainPairView):
    serializer_class = EmailTokenObtainPairSerializer
    permission_classes = [AllowAny]

class RefreshTokenView(TokenRefreshView):
    permission_classes = [AllowAny]
