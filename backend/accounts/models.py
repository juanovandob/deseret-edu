from django.db import models
from django.contrib.auth.models import AbstractUser

from accounts.roles import AVAILABLE_ROLES


class User(AbstractUser):
    """
    Custom user model that extends the default Django AbstractUser.
    Personalized user model of Deseret Edu.
    """
    first_name = models.CharField("nombres", max_length=150, blank=False)
    last_name = models.CharField("apellidos", max_length=150, blank=False)

    REQUIRED_FIELDS = ["first_name", "last_name"]

    class Meta(AbstractUser.Meta):
        permissions = [
            (
                "assign_user_roles",
                "Can assign roles to users",
            ),
            (
                "reset_user_password",
                "Can reset user passwords",
            )
        ]

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.username})"

    @property
    def role(self):
        """
        Name of the account's single role, or None.

        Returns None when the account has no group, more than one group,
        or a group that is not one of AVAILABLE_ROLES.
        """
        names = [group.name for group in self.groups.all()]
        if len(names) == 1 and names[0] in AVAILABLE_ROLES:
            return names[0]
        return None


