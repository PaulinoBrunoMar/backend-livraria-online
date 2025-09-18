from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    full_name = models.CharField(max_length=200, blank=True)
    address = models.TextField(blank=True)

    def __str__(self):
        return self.username or self.email