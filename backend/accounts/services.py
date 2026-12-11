from django.contrib.auth.models import Group
from django.core.exceptions import ValidationError
from django.db import transaction

from .roles import ROLE_ADMINISTRADOR_SISTEMA, validate_role


@transaction.atomic
def assign_role(user, role_name):
    """
    Assign the account's single role, replacing any previous one.

    This is the only supported way to change an account's role.
    is_staff is True only for the system administrator role, except for
    superusers, who always keep it.
    """
    if user.pk is None:
        raise ValueError("The user must be saved before assigning a role.")

    validate_role(role_name)

    try:
        group = Group.objects.get(name=role_name)
    except Group.DoesNotExist:
        raise ValidationError(
            "El grupo del rol no existe. Ejecute el comando setup_roles."
        )

    user.groups.set([group])
    user.is_staff = user.is_superuser or role_name == ROLE_ADMINISTRADOR_SISTEMA
    user.save(update_fields=["is_staff"])
    return user
