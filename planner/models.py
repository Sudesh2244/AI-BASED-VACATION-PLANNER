from django.db import models

class UserAccount(models.Model):
    fullname = models.CharField(max_length=100)
    username = models.CharField(max_length=100, unique=True)
    password = models.CharField(max_length=128)

    mobile_number = models.CharField(max_length=15, unique=True)

    def __str__(self):
        return self.username
