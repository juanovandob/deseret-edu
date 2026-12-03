
import pytest
from django.core.exceptions import ValidationError

from accounts.roles import (
    ROLE_DIRECCION,
    ROLE_ADMINISTRACION,
    ROLE_DOCENTE,
    ROLE_ADMINISTRADOR_SISTEMA,
    validate_role_combination,
)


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

