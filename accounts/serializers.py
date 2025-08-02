from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError as DjangoValidationError
from rest_framework import serializers

from accounts.models import User


class UserEmailSignupSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)
    password_confirm = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ("email", "password", "password_confirm")

    def validate_email(self, email):
        """
        Validate email uniqueness
        """

        if not email:
            raise serializers.ValidationError("Email is required.")

        email = email.lower().strip()
        existing_email_user = User.objects.filter(email=email).exists()
        if existing_email_user:
            raise serializers.ValidationError(
                "User with email: {} already exists".format(email)
            )
        return email

    def validate_password(self, password):
        """
        Validate password using django validators
        """

        if not password:
            raise serializers.ValidationError("Password is required.")

        try:
            # Django's password validation
            validate_password(password)
        except DjangoValidationError as e:
            raise serializers.ValidationError(list(e.messages))

        return password

    def validate(self, attrs):
        """
        Validate password confirmation
        """

        password = attrs.get("password")
        password_confirm = attrs.get("password_confirm")

        if password != password_confirm:
            raise serializers.ValidationError(
                {"password_confirm": "Passwords don't match."}
            )

        return attrs

    def create(self, validated_data):
        """
        Create validated user
        """

        validated_data.pop("password_confirm")
        user = User.objects.create_user(
            email=validated_data["email"], password=validated_data["password"]
        )
        return user
