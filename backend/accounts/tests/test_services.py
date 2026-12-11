import pytest
from django.contrib.auth.models import Group
from django.core.exceptions import ValidationError

from accounts.models import User
from accounts.roles import (
    AVAILABLE_ROLES,
    ROLE_ADMINISTRACION,
    ROLE_ADMINISTRADOR_SISTEMA,
    ROLE_DIRECCION,
    ROLE_DOCENTE,
)
from accounts.services import assign_role


@pytest.fixture
def role_groups():
    return {
        role_name: Group.objects.create(name=role_name)
        for role_name in AVAILABLE_ROLES
    }


@pytest.mark.parametrize("role_name", AVAILABLE_ROLES)
@pytest.mark.django_db
def test_assign_role_sets_exactly_one_group_and_user_role(role_name, role_groups):
    user = User.objects.create_user(
        username=f"user_{AVAILABLE_ROLES.index(role_name)}",
        password="x",
        first_name="Test",
        last_name="User",
    )

    assign_role(user, role_name)

    assert list(user.groups.all()) == [role_groups[role_name]]
    assert user.role == role_name


@pytest.mark.django_db
def test_assign_role_replaces_previous_role(role_groups):
    user = User.objects.create_user(
        username="replace_role",
        password="x",
        first_name="Test",
        last_name="User",
    )
    user.groups.add(role_groups[ROLE_DOCENTE])

    assign_role(user, ROLE_DIRECCION)

    assert list(user.groups.all()) == [role_groups[ROLE_DIRECCION]]


@pytest.mark.parametrize(
    ("role_name", "expected_is_staff"),
    [
        (ROLE_DIRECCION, False),
        (ROLE_ADMINISTRACION, False),
        (ROLE_DOCENTE, False),
        (ROLE_ADMINISTRADOR_SISTEMA, True),
    ],
)
@pytest.mark.django_db
def test_assign_role_sets_is_staff_for_system_administrator_only(
    role_name, expected_is_staff, role_groups
):
    user = User.objects.create_user(
        username=f"staff_{AVAILABLE_ROLES.index(role_name)}",
        password="x",
        first_name="Test",
        last_name="User",
    )

    assign_role(user, role_name)

    assert user.is_staff is expected_is_staff


@pytest.mark.django_db
def test_assign_role_clears_is_staff_when_leaving_system_administrator(role_groups):
    user = User.objects.create_user(
        username="leave_system_admin",
        password="x",
        first_name="Test",
        last_name="User",
    )
    assign_role(user, ROLE_ADMINISTRADOR_SISTEMA)

    assign_role(user, ROLE_DOCENTE)

    assert user.is_staff is False


@pytest.mark.django_db
def test_assign_role_preserves_superuser_staff_status(role_groups):
    user = User.objects.create_superuser(
        username="superuser",
        password="x",
        first_name="Test",
        last_name="User",
    )

    assign_role(user, ROLE_DOCENTE)

    assert user.is_staff is True


@pytest.mark.django_db
def test_assign_role_rejects_unknown_role_without_changing_user(role_groups):
    user = User.objects.create_user(
        username="unknown_role",
        password="x",
        first_name="Test",
        last_name="User",
    )
    user.groups.add(role_groups[ROLE_DOCENTE])
    user.is_staff = True
    user.save(update_fields=["is_staff"])

    with pytest.raises(ValidationError):
        assign_role(user, "Otro")

    assert list(user.groups.all()) == [role_groups[ROLE_DOCENTE]]
    assert user.is_staff is True


@pytest.mark.django_db
def test_assign_role_rejects_a_collection_as_role_name(role_groups):
    user = User.objects.create_user(
        username="collection_role",
        password="x",
        first_name="Test",
        last_name="User",
    )

    with pytest.raises(ValidationError):
        assign_role(user, {ROLE_DOCENTE})


@pytest.mark.django_db
def test_assign_role_missing_group_preserves_previous_role(role_groups):
    user = User.objects.create_user(
        username="missing_group",
        password="x",
        first_name="Test",
        last_name="User",
    )
    user.groups.add(role_groups[ROLE_DOCENTE])
    role_groups[ROLE_DIRECCION].delete()

    with pytest.raises(ValidationError, match="setup_roles"):
        assign_role(user, ROLE_DIRECCION)

    assert list(user.groups.all()) == [role_groups[ROLE_DOCENTE]]


@pytest.mark.django_db
def test_assign_role_rejects_an_unsaved_user():
    user = User(username="x")

    with pytest.raises(ValueError):
        assign_role(user, ROLE_DOCENTE)


@pytest.mark.django_db
def test_assign_role_returns_the_same_user(role_groups):
    user = User.objects.create_user(
        username="same_user",
        password="x",
        first_name="Test",
        last_name="User",
    )

    assert assign_role(user, ROLE_DOCENTE) is user
