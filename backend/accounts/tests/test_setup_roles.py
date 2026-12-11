from io import StringIO

import pytest
from django.contrib.auth.models import Group, Permission
from django.core.management import CommandError, call_command

from accounts.models import User
from accounts.roles import (
    AVAILABLE_ROLES,
    ROLE_ADMINISTRACION,
    ROLE_ADMINISTRADOR_SISTEMA,
    ROLE_DIRECCION,
    ROLE_DOCENTE,
    ROLE_PERMISSIONS,
)
from accounts.services import assign_role


@pytest.mark.django_db
def test_setup_roles_creates_all_role_groups():
    call_command("setup_roles", stdout=StringIO())

    assert set(Group.objects.values_list("name", flat=True)) == set(AVAILABLE_ROLES)


@pytest.mark.django_db
def test_setup_roles_is_idempotent():
    call_command("setup_roles", stdout=StringIO())
    first_group_ids = set(Group.objects.values_list("id", flat=True))
    first_permissions = {
        group.name: set(group.permissions.values_list("id", flat=True))
        for group in Group.objects.filter(name__in=AVAILABLE_ROLES)
    }

    call_command("setup_roles", stdout=StringIO())
    second_group_ids = set(Group.objects.values_list("id", flat=True))
    second_permissions = {
        group.name: set(group.permissions.values_list("id", flat=True))
        for group in Group.objects.filter(name__in=AVAILABLE_ROLES)
    }

    assert second_group_ids == first_group_ids
    assert second_permissions == first_permissions


@pytest.mark.parametrize("role_name", AVAILABLE_ROLES)
@pytest.mark.django_db
def test_setup_roles_syncs_permissions_from_role_configuration(role_name):
    call_command("setup_roles", stdout=StringIO())
    group = Group.objects.get(name=role_name)
    permission_names = {
        f"{permission.content_type.app_label}.{permission.codename}"
        for permission in group.permissions.select_related("content_type")
    }

    assert permission_names == ROLE_PERMISSIONS[role_name]


@pytest.mark.django_db
def test_system_administrator_has_exactly_the_five_account_permissions():
    call_command("setup_roles", stdout=StringIO())
    group = Group.objects.get(name=ROLE_ADMINISTRADOR_SISTEMA)
    permission_names = {
        f"{permission.content_type.app_label}.{permission.codename}"
        for permission in group.permissions.select_related("content_type")
    }

    assert permission_names == {
        "accounts.view_user",
        "accounts.add_user",
        "accounts.change_user",
        "accounts.assign_user_roles",
        "accounts.reset_user_password",
    }


@pytest.mark.django_db
def test_setup_roles_removes_permissions_not_in_role_configuration():
    group = Group.objects.create(name=ROLE_DOCENTE)
    view_user = Permission.objects.get(
        content_type__app_label="accounts",
        codename="view_user",
    )
    group.permissions.add(view_user)

    call_command("setup_roles", stdout=StringIO())

    assert not group.permissions.filter(pk=view_user.pk).exists()


@pytest.mark.django_db
def test_direccion_permissions_include_administracion_permissions(monkeypatch):
    monkeypatch.setattr(
        "accounts.management.commands.setup_roles.ROLE_PERMISSIONS",
        {
            ROLE_ADMINISTRACION: {"accounts.view_user"},
            ROLE_DIRECCION: {"accounts.view_user", "accounts.change_user"},
            ROLE_DOCENTE: set(),
            ROLE_ADMINISTRADOR_SISTEMA: set(),
        },
    )

    call_command("setup_roles", stdout=StringIO())

    direccion_permissions = set(
        Group.objects.get(name=ROLE_DIRECCION).permissions.values_list(
            "codename", flat=True
        )
    )
    administracion_permissions = set(
        Group.objects.get(name=ROLE_ADMINISTRACION).permissions.values_list(
            "codename", flat=True
        )
    )

    assert direccion_permissions == {"view_user", "change_user"}
    assert administracion_permissions == {"view_user"}


@pytest.mark.django_db
def test_missing_permission_rolls_back_created_groups(monkeypatch):
    monkeypatch.setattr(
        "accounts.management.commands.setup_roles.ROLE_PERMISSIONS",
        {
            ROLE_DIRECCION: set(),
            ROLE_ADMINISTRACION: set(),
            ROLE_DOCENTE: {"accounts.no_existe"},
            ROLE_ADMINISTRADOR_SISTEMA: set(),
        },
    )

    with pytest.raises(CommandError, match="accounts.no_existe"):
        call_command("setup_roles", stdout=StringIO())

    assert Group.objects.count() == 0


@pytest.mark.django_db
def test_setup_roles_does_not_change_unrelated_groups():
    view_user = Permission.objects.get(
        content_type__app_label="accounts",
        codename="view_user",
    )
    other_group = Group.objects.create(name="Otro")
    other_group.permissions.add(view_user)

    call_command("setup_roles", stdout=StringIO())

    other_group.refresh_from_db()
    assert other_group.permissions.filter(pk=view_user.pk).exists()


@pytest.mark.django_db
def test_setup_roles_does_not_remove_users_from_groups():
    group = Group.objects.create(name=ROLE_DOCENTE)
    user = User.objects.create_user(
        username="group_member",
        password="x",
        first_name="Test",
        last_name="User",
    )
    user.groups.add(group)

    call_command("setup_roles", stdout=StringIO())

    assert user.groups.filter(pk=group.pk).exists()


@pytest.mark.django_db
def test_setup_roles_integrates_with_assign_role():
    call_command("setup_roles", stdout=StringIO())
    user = User.objects.create_user(
        username="assigned_role",
        password="x",
        first_name="Test",
        last_name="User",
    )

    assign_role(user, ROLE_DOCENTE)

    assert user.role == ROLE_DOCENTE


@pytest.mark.django_db
def test_setup_roles_output_contains_each_role_name():
    output = StringIO()

    call_command("setup_roles", stdout=output)

    for role_name in AVAILABLE_ROLES:
        assert role_name in output.getvalue()
