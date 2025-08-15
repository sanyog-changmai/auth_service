import requests
import json
from django.conf import settings
from services.sms.endpoints import login_otp_sms_endpoint
from requests.exceptions import RequestException, Timeout, ConnectionError, HTTPError
from services.constants import SMS_FAILURE_MESSAGE


def send_login_otp(phone, otp):

    sms_api_url = login_otp_sms_endpoint.get_url()
    payload = {
        "recipients": [str(phone)],
        "message": "Your login OTP is {}".format(otp)
    }
    headers = {
        'Content-Type': 'application/json',
        'x-api-key': settings.TEXTBEE_API_KEY,
    }

    try:
        response = requests.request("POST", sms_api_url, data=json.dumps(payload), headers=headers)
        response.raise_for_status()
        try:
            json_data = response.json()
        except ValueError:
            return {
                "success": False,
                "error": "Invalid response from SMS provider.",
                "message": SMS_FAILURE_MESSAGE
            }

        return {
            "success": True,
            "error": None,
            "message": "OTP sent successfully.",
            "data": json_data["data"]
        }
    except (Timeout, ConnectionError) as e:
        return {
            "success": False,
            "error": "Network error.",
            "message": "Failed to send OTP sms due to connectivity issues."
        }

    except HTTPError as e:
        return {
            "success": False,
            "error": "HTTP error from SMS provider.",
            "message": SMS_FAILURE_MESSAGE
        }

    except RequestException as e:
        return {
            "success": False,
            "error": "Service unavailable.",
            "message": SMS_FAILURE_MESSAGE
        }
