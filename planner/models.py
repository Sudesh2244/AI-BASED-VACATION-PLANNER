from django.db import models
from django.utils import timezone

class UserAccount(models.Model):
    fullname = models.CharField(max_length=100)
    username = models.CharField(max_length=100, unique=True)
    password = models.CharField(max_length=128)
    mobile_number = models.CharField(max_length=15, unique=True)
    email = models.EmailField(unique=True, null=True, blank=True)

    def __str__(self):
        return self.username


class EmailOTP(models.Model):
    user = models.ForeignKey(
        UserAccount,
        on_delete=models.CASCADE,
        related_name='email_otps'
    )
    otp_code = models.CharField(max_length=6)
    purpose = models.CharField(max_length=20, choices=[('verify', 'Verify'), ('forgot', 'Forgot')])
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.user.username} - {self.purpose} OTP"
