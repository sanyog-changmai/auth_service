import random
from accounts.constants import DEFAULT_OTP_LENGTH


def generate_numeric_otp(length=DEFAULT_OTP_LENGTH):
    return ''.join([str(random.randint(0, 9)) for _ in range(length)])
