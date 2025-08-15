from django.conf import settings


class CreateSendLoginOtpEndpoint:
    OTP_MESSAGE_ENDPOINT = "/gateway/devices/{device_id}/send-sms".format(device_id=settings.TEXTBEE_DEVICE_ID)

    def __init__(self):
        self._host_url = settings.TEXTBEE_BASE_URL

    def get_url(self):
        return self._host_url + str(self.OTP_MESSAGE_ENDPOINT)


login_otp_sms_endpoint = CreateSendLoginOtpEndpoint()
