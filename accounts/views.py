from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from accounts.serializers import UserEmailSignupSerializer, UserPhoneSignupSerializer

from accounts.utils import generate_numeric_otp
from services.sms.tasks import send_login_otp
from accounts.constants import FIX_SERIALIZER_ERROR_MESSAGE


class AuthHealthCheckView(APIView):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.message = None

    def get(self, request, *args, **kwargs):
        self.message = "Auth service is up and running."
        return Response(
            {"success": True, "error": None, "message": self.message, "data": None},
            status=status.HTTP_200_OK,
        )


class EmailSignupView(APIView):

    def post(self, request, *args, **kwargs):

        user_credential_data = self.request.data
        serialized_user_credential_data = UserEmailSignupSerializer(
            data=user_credential_data
        )

        if not serialized_user_credential_data.is_valid():
            return Response(
                {
                    "success": False,
                    "error": "Validation Error",
                    "message": FIX_SERIALIZER_ERROR_MESSAGE,
                    "data": {"errors": serialized_user_credential_data.errors},
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        user_obj = serialized_user_credential_data.save()

        return Response(
            {
                "success": True,
                "error": None,
                "message": "Account created successfully using email.",
                "data": {
                    "id": user_obj.id,
                    "email": user_obj.email,
                },
            }
        )


class PhoneSignupView(APIView):

    def post(self, request, *args, **kwargs):

        user_credential_data = self.request.data
        serialized_user_credential_data = UserPhoneSignupSerializer(
            data=user_credential_data
        )

        if not serialized_user_credential_data.is_valid():
            return Response(
                {
                    "success": False,
                    "error": "Validation Error",
                    "message": FIX_SERIALIZER_ERROR_MESSAGE,
                    "data": {"errors": serialized_user_credential_data.errors},
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        # Send login otp
        phone_number = serialized_user_credential_data["phone"]
        otp = generate_numeric_otp()
        sms_response = send_login_otp(phone_number, otp)

        if not sms_response or not sms_response["success"]:
            return Response(
                {
                    "success": False,
                    "error": sms_response["data"],
                    "message": FIX_SERIALIZER_ERROR_MESSAGE,
                    "data": {"errors": serialized_user_credential_data.errors},
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        return Response(
            {
                "success": False,
                "error": None,
                "message": "OTP sent successfully.",
                "data": sms_response["data"],
            },
            status=status.HTTP_400_BAD_REQUEST,
        )








