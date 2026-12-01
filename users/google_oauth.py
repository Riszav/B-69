import requests
import os
from rest_framework.generics import CreateAPIView
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken

from .models import CustomUser
from .serializers import OAuthCodeSerializer


class GoogleLoginAPIView(CreateAPIView):
    serializer_class = OAuthCodeSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        code = serializer.validated_data["code"]

        token_data = requests.post(
            url="https://oauth2.googleapis.com/token",
            data={
                "code": code,
                "client_id": os.environ.get("GOOGLE_CLIENT_ID"),
                "client_secret": os.environ.get("GOOGLE_CLIENT_SECRET"),
                "redirect_uri": os.environ.get("GOOGLE_REDIRECT_URI"),
                "grant_type": "authorization_code",
            },
        ).json()

        access_token = token_data.get("access_token")

        if not access_token:
            return Response({"error": f"Invalid request: {token_data}"})

        user_info = requests.get(
            url="https://www.googleapis.com/oauth2/v3/userinfo",
            params={"alt": "json"},
            headers={"Authorization": f"Bearer {access_token}"},
        ).json()

        print("=" * 50)
        print(user_info)

        email = user_info.get("email")

        user, created = CustomUser.objects.get_or_create(email=email)

        refresh = RefreshToken.for_user(user)
        refresh["email"] = user.email

        return Response(
            {
                "access": str(refresh.access_token),
                "refresh": str(refresh),
            }
        )
