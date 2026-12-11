from django.contrib.auth.models import Group, Permission
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from accounts.roles import AVAILABLE_ROLES, ROLE_PERMISSIONS


class Command(BaseCommand):
    help = "Crea o sincroniza los grupos de roles y sus permisos."

    def handle(self, *args, **options):
        with transaction.atomic():
            groups = {}
            group_status = {}
            for role_name in AVAILABLE_ROLES:
                groups[role_name], created = Group.objects.get_or_create(
                    name=role_name
                )
                group_status[role_name] = "creado" if created else "existente"

            resolved_permissions = {}
            invalid_permissions = set()
            for role_name in AVAILABLE_ROLES:
                role_permissions = set()
                for permission_name in ROLE_PERMISSIONS[role_name]:
                    app_label, _, codename = permission_name.partition(".")
                    try:
                        permission = Permission.objects.get(
                            content_type__app_label=app_label,
                            codename=codename,
                        )
                    except (
                        Permission.DoesNotExist,
                        Permission.MultipleObjectsReturned,
                    ):
                        invalid_permissions.add(permission_name)
                    else:
                        role_permissions.add(permission)
                resolved_permissions[role_name] = role_permissions

            if invalid_permissions:
                names = ", ".join(sorted(invalid_permissions))
                raise CommandError(
                    f"Permisos inexistentes o ambiguos: {names}"
                )

            for role_name in AVAILABLE_ROLES:
                permissions = resolved_permissions[role_name]
                groups[role_name].permissions.set(permissions)
                self.stdout.write(
                    f"{role_name}: grupo {group_status[role_name]}, "
                    f"{len(permissions)} permisos"
                )

            self.stdout.write(
                f"Sincronización completada: {len(AVAILABLE_ROLES)} grupos de roles."
            )
