
import pytest
from django.contrib import admin
from django.core.exceptions import ValidationError

from accounts.admin import CustomUserCreationForm, UserAdmin
from accounts.models import User
from accounts.roles import (
    ROLE_DIRECCION,
    ROLE_ADMINISTRACION,
    ROLE_DOCENTE,
    ROLE_ADMINISTRADOR_SISTEMA,
    validate_role_combination,
)


def test_user_is_registered_in_admin():
    assert User in admin.site._registry
    assert isinstance(admin.site._registry[User], UserAdmin)


@pytest.mark.django_db
def test_admin_user_creation_form_requires_first_and_last_name():
    form = CustomUserCreationForm(
        data={
            "username": "docente1",
            "first_name": "",
            "last_name": "",
            "usable_password": "true",
            "password1": "ClaveSegura2027!",
            "password2": "ClaveSegura2027!",
        }
    )
    assert not form.is_valid()
    assert "first_name" in form.errors
    assert "last_name" in form.errors


@pytest.mark.django_db
def test_admin_user_creation_form_accepts_valid_data():
    form = CustomUserCreationForm(
        data={
            "username": "docente1",
            "first_name": "María",
            "last_name": "Pérez",
            "usable_password": "true",
            "password1": "ClaveSegura2027!",
            "password2": "ClaveSegura2027!",
        }
    )
    assert form.is_valid(), form.errors


@pytest.mark.parametrize(
    "roles",
    [
        {ROLE_DIRECCION},
        {ROLE_ADMINISTRACION},
        {ROLE_DOCENTE},
        {ROLE_ADMINISTRADOR_SISTEMA},
        {ROLE_ADMINISTRACION, ROLE_DOCENTE},
    ],
)
def test_allowed_role_combinations(roles):
    validate_role_combination(roles)


@pytest.mark.parametrize(
    "roles",
    [
        {ROLE_DIRECCION, ROLE_DOCENTE},
        {ROLE_DIRECCION, ROLE_ADMINISTRACION},
        {ROLE_ADMINISTRADOR_SISTEMA, ROLE_DOCENTE},
        {ROLE_ADMINISTRACION, ROLE_ADMINISTRADOR_SISTEMA},
        set(),
        {"Unknown role"},
    ],
)
def test_disallowed_role_combinations(roles):
    with pytest.raises(ValidationError):
        validate_role_combination(roles)

