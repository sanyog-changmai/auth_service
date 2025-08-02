from django.urls import path

from accounts.views import AuthHealthCheckView, EmailSignupView

urlpatterns = [
    path("healthcheck/", view=AuthHealthCheckView.as_view(), name="auth_healthcheck"),
    path("email/signup", view=EmailSignupView.as_view(), name="email_signup"),
]
