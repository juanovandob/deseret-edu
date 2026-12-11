
"""
Institutional roles for Deseret Edu.

These constants are used as Django authentication group names.
A user has exactly one role.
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

ROLE_CHOICES = [(role, role) for role in AVAILABLE_ROLES]


def validate_role(role_name):
    """Validate that a role name is one of the available roles."""
    if not isinstance(role_name, str) or role_name not in AVAILABLE_ROLES:
        raise ValidationError("El rol seleccionado no es válido.")


# Modules add their permissions here as they are created; setup_roles syncs the groups.
ADMINISTRACION_PERMISSIONS = frozenset()
DIRECCION_EXCLUSIVE_PERMISSIONS = frozenset()
# Dirección always includes every Administración permission.
DIRECCION_PERMISSIONS = ADMINISTRACION_PERMISSIONS | DIRECCION_EXCLUSIVE_PERMISSIONS
DOCENTE_PERMISSIONS = frozenset()
SISTEMA_PERMISSIONS = frozenset({
    "accounts.view_user",
    "accounts.add_user",
    "accounts.change_user",
    "accounts.assign_user_roles",
    "accounts.reset_user_password",
})

ROLE_PERMISSIONS = {
    ROLE_DIRECCION: DIRECCION_PERMISSIONS,
    ROLE_ADMINISTRACION: ADMINISTRACION_PERMISSIONS,
    ROLE_DOCENTE: DOCENTE_PERMISSIONS,
    ROLE_ADMINISTRADOR_SISTEMA: SISTEMA_PERMISSIONS,
}
