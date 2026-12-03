
"""
Institutional roles for Deseret Edu.

These constants are used as Django authentication group names.
"""

from django.core.exceptions import ValidationError


ROLE_DIRECCION = "Dirección"
ROLE_ADMINISTRACION = "Administración"
ROLE_DOCENTE = "Docente"
ROLE_ADMINISTRADOR_SISTEMA = "Administrador del sistema"


AVAILABLE_ROLES = [
    ROLE_DIRECCION,
    ROLE_ADMINISTRACION,
    ROLE_DOCENTE,
    ROLE_ADMINISTRADOR_SISTEMA,
]


# Allowed role combinations for an account.
# Each combination is represented as a frozenset.

ALLOWED_ROLE_COMBINATIONS = {
    frozenset({ROLE_DIRECCION}),
    frozenset({ROLE_ADMINISTRACION}),
    frozenset({ROLE_DOCENTE}),
    frozenset({ROLE_ADMINISTRADOR_SISTEMA}),
    frozenset({ROLE_ADMINISTRACION, ROLE_DOCENTE}),
}


def validate_role_combination(role_names):
    """
    Validate whether a role combination is allowed.
    """

    combination = frozenset(role_names)

    if combination not in ALLOWED_ROLE_COMBINATIONS:
        raise ValidationError(
            "La combinación de roles seleccionada no está permitida."
        )
