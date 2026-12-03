from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    """
    Custom user model that extends the default Django AbstractUser.
    Personalized user model of Deseret Edu.
    """
    first_name = models.CharField(max_length=150, blank=False)
    last_name = models.CharField(max_length=150, blank=False)
    
    class Meta:
        permissions = [
            (
                "assing_user_roles",
                "Can assign roles to users",
            ),
            (
                "reset_user_password",
                "Can reset user passwords",
            )
        ]

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.username})"


# Create your models here.
