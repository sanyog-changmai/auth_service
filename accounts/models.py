from django.contrib.auth.models import (
    AbstractBaseUser,
    BaseUserManager,
    PermissionsMixin,
)
from django.db import models
from django.db.models import Q, CheckConstraint


class UserManager(BaseUserManager):
    def create_user(self, email=None, password=None, **extra_fields):
        if not email:
            raise ValueError("Email must be provided")
        if not password:
            raise ValueError("Password must be provided")

        # Normalize email if present
        if email:
            email = self.normalize_email(email)
            extra_fields["email"] = email

        user = self.model(**extra_fields)

        if password:
            user.set_password(password)  # hashes the password
        else:
            user.set_unusable_password()

        user.save()
        return user

    def create_superuser(self, email, password, **extra_fields):
        if not email:
            raise ValueError("Superuser must have an email")
        if not password:
            raise ValueError("Superuser must have a password")

        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        return self.create_user(email=email, password=password, **extra_fields)


class User(AbstractBaseUser, PermissionsMixin):

    # Identify and authentication
    email = models.EmailField(unique=True, null=True, blank=True)
    password = models.CharField(max_length=128)
    is_email_verified = models.BooleanField(default=False)
    phone = models.CharField(max_length=15, unique=True, null=True, blank=True)
    is_phone_verified = models.BooleanField(default=False)

    # Status Flags
    is_active = models.BooleanField(default=True)
    is_blocked = models.BooleanField(default=False)
    is_staff = models.BooleanField(default=False)
    is_superuser = models.BooleanField(default=False)

    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    last_login = models.DateTimeField(null=True, blank=True)

    USERNAME_FIELD = "email"  # You can override auth behavior if using phone login too
    REQUIRED_FIELDS = []  # required only when using `createsuperuser`

    objects = UserManager()

    class Meta:
        constraints = [
            CheckConstraint(
                check=Q(email__isnull=False) | Q(phone__isnull=False),
                name='email_or_phone_required'
            )
        ]

    def __str__(self):
        return self.email or self.phone
