import pytest
from django.contrib.auth.models import Group

from accounts.models import User
from accounts.roles import AVAILABLE_ROLES, ROLE_ADMINISTRACION, ROLE_DOCENTE


@pytest.mark.django_db
def test_role_is_none_when_user_has_no_groups():
    user = User.objects.create_user(
        username="no_groups",
        password="x",
        first_name="Test",
        last_name="User",
    )

    assert user.role is None


@pytest.mark.parametrize("role_name", AVAILABLE_ROLES)
@pytest.mark.django_db
def test_role_returns_the_single_valid_group(role_name):
    user = User.objects.create_user(
        username=f"user_{AVAILABLE_ROLES.index(role_name)}",
        password="x",
        first_name="Test",
        last_name="User",
    )
    group = Group.objects.create(name=role_name)
    user.groups.add(group)

    assert user.role == role_name


@pytest.mark.django_db
def test_role_is_none_when_user_has_two_groups():
    user = User.objects.create_user(
        username="two_groups",
        password="x",
        first_name="Test",
        last_name="User",
    )
    groups = [
        Group.objects.create(name=ROLE_DOCENTE),
        Group.objects.create(name=ROLE_ADMINISTRACION),
    ]
    user.groups.set(groups)

    assert user.role is None


@pytest.mark.django_db
def test_role_is_none_for_a_group_that_is_not_available():
    user = User.objects.create_user(
        username="unknown_role",
        password="x",
        first_name="Test",
        last_name="User",
    )
    group = Group.objects.create(name="Otro")
    user.groups.add(group)

    assert user.role is None


@pytest.mark.django_db
def test_role_reflects_replaced_group():
    user = User.objects.create_user(
        username="replaced_group",
        password="x",
        first_name="Test",
        last_name="User",
    )
    first_group = Group.objects.create(name=ROLE_DOCENTE)
    other_group = Group.objects.create(name=ROLE_ADMINISTRACION)
    user.groups.add(first_group)

    assert user.role == ROLE_DOCENTE

    user.groups.set([other_group])

    assert user.role == ROLE_ADMINISTRACION


@pytest.mark.django_db
def test_required_fields_include_email_first_name_and_last_name():
    assert set(User.REQUIRED_FIELDS) == {"first_name", "last_name"}


@pytest.mark.django_db
def test_name_fields_have_spanish_verbose_names():
    assert User._meta.get_field("first_name").verbose_name == "nombres"
    assert User._meta.get_field("last_name").verbose_name == "apellidos"
