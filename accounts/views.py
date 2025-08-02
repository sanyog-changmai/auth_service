from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from accounts.serializers import UserEmailSignupSerializer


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
            user_credential_data
        )

        if not serialized_user_credential_data.is_valid():
            return Response(
                {
                    "success": True,
                    "error": "Validation Error",
                    "message": "Please fix following errors",
                    "data": {"errors": serialized_user_credential_data.errors},
                },
                status=status.HTTP_400_BAD_REQUEST,
            )
