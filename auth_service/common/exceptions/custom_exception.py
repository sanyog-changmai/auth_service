from rest_framework.views import exception_handler
from rest_framework.response import Response
from rest_framework import status


def custom_exception_handler(exc, context):
    # First, let DRF handle known exceptions (ValidationError, NotAuthenticated, etc.)
    response = exception_handler(exc, context)

    if response is not None:
        return Response({
            "success": False,
            "message": response.data.get('detail', 'Request failed'),
            "developer_message": str(exc),
            "status_code": response.status_code
        }, status=response.status_code)

    # If DRF couldn't handle it, return your default
    return Response({
        "success": False,
        "message": "OOPs something went wrong!",
        "developer_message": str(exc),
        "status_code": status.HTTP_503_SERVICE_UNAVAILABLE
    }, status=status.HTTP_503_SERVICE_UNAVAILABLE)
