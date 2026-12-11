import pytest
from django.core.exceptions import ValidationError

from accounts.roles import (
    ADMINISTRACION_PERMISSIONS,
    AVAILABLE_ROLES,
    DIRECCION_PERMISSIONS,
    ROLE_ADMINISTRACION,
    ROLE_ADMINISTRADOR_SISTEMA,
    ROLE_CHOICES,
    ROLE_DIRECCION,
    ROLE_DOCENTE,
    ROLE_PERMISSIONS,
    validate_role,
)


@pytest.mark.parametrize(
    "role",
    [
        ROLE_DIRECCION,
        ROLE_ADMINISTRACION,
        ROLE_DOCENTE,
        ROLE_ADMINISTRADOR_SISTEMA,
    ],
)
def test_validate_role_accepts_available_roles(role):
    validate_role(role)


@pytest.mark.parametrize(
    "role",
    [
        "Unknown role",
        "",
        None,
        123,
        {ROLE_DOCENTE},
        [ROLE_DOCENTE],
        (ROLE_DOCENTE,),
    ],
)
def test_validate_role_rejects_invalid_values(role):
    with pytest.raises(ValidationError, match="El rol seleccionado no es válido."):
        validate_role(role)


def test_available_roles_and_choices_contain_exactly_the_four_roles():
    expected_roles = {
        ROLE_DIRECCION,
        ROLE_ADMINISTRACION,
        ROLE_DOCENTE,
        ROLE_ADMINISTRADOR_SISTEMA,
    }

    assert len(AVAILABLE_ROLES) == 4
    assert set(AVAILABLE_ROLES) == expected_roles
    assert ROLE_CHOICES == [(role, role) for role in AVAILABLE_ROLES]


def test_role_permissions_have_exactly_the_available_roles():
    assert set(ROLE_PERMISSIONS) == set(AVAILABLE_ROLES)


def test_direccion_permissions_include_administracion_permissions():
    assert DIRECCION_PERMISSIONS.issuperset(ADMINISTRACION_PERMISSIONS)


def test_role_permissions_use_app_label_codename_format():
    for permissions in ROLE_PERMISSIONS.values():
        for permission in permissions:
            assert permission.count(".") == 1
            app_label, codename = permission.split(".")
            assert app_label
            assert codename
