from django.contrib.auth.models import Group
from django.urls import reverse
import pytest

from accounts.admin import UserChangeForm, UserCreationForm
from accounts.models import User
from accounts.roles import (
    AVAILABLE_ROLES,
    ROLE_ADMINISTRADOR_SISTEMA,
    ROLE_DIRECCION,
    ROLE_DOCENTE,
)
from accounts.services import assign_role


PASSWORD = "Contrasena-Segura-123"


def valid_creation_data(username, role):
    return {
        "username": username,
        "first_name": "Test",
        "last_name": "User",
        "email": "",
        "role": role,
        "password1": PASSWORD,
        "password2": PASSWORD,
    }


@pytest.mark.django_db
def test_creation_form_requires_a_role(roles_ready):
    form = UserCreationForm(data=valid_creation_data("missing_role", ""))

    assert not form.is_valid()
    assert "Seleccione un rol." in form.errors["role"]


@pytest.mark.django_db
def test_creation_form_rejects_unknown_role(roles_ready):
    form = UserCreationForm(data=valid_creation_data("unknown_role", "Otro"))

    assert not form.is_valid()
    assert "role" in form.errors


@pytest.mark.parametrize("role_name", AVAILABLE_ROLES)
@pytest.mark.django_db
def test_creation_form_accepts_each_available_role(role_name, roles_ready):
    form = UserCreationForm(
        data=valid_creation_data(
            f"create_{AVAILABLE_ROLES.index(role_name)}",
            role_name,
        )
    )

    assert form.is_valid(), form.errors


@pytest.mark.django_db
def test_creation_form_requires_role_group_to_exist(roles_ready):
    Group.objects.all().delete()
    form = UserCreationForm(
        data=valid_creation_data("missing_group", ROLE_DOCENTE)
    )

    assert not form.is_valid()
    assert "setup_roles" in str(form.errors["role"])


@pytest.mark.django_db
def test_change_form_requires_role_and_initializes_current_role(
    make_user, roles_ready
):
    user = make_user("change_form", ROLE_DOCENTE)

    form = UserChangeForm(instance=user)

    assert form.fields["role"].required is True
    assert form["role"].value() == ROLE_DOCENTE


@pytest.mark.django_db
def test_change_form_does_not_require_role_for_superuser(roles_ready):
    user = User.objects.create_superuser(
        username="technical_superuser",
        password=PASSWORD,
        first_name="Test",
        last_name="User",
    )

    form = UserChangeForm(instance=user)

    assert form.fields["role"].required is False


@pytest.mark.django_db
def test_system_administrator_can_view_user_list(client, make_user, roles_ready):
    admin_user = make_user("system_admin_list", ROLE_ADMINISTRADOR_SISTEMA)
    client.force_login(admin_user)

    response = client.get(reverse("admin:accounts_user_changelist"))

    assert response.status_code == 200


@pytest.mark.django_db
def test_system_administrator_can_create_user_with_role(
    client, make_user, roles_ready
):
    admin_user = make_user("system_admin_create", ROLE_ADMINISTRADOR_SISTEMA)
    client.force_login(admin_user)

    response = client.post(
        reverse("admin:accounts_user_add"),
        {
            **valid_creation_data("created_teacher", ROLE_DOCENTE),
            "_save": "Guardar",
        },
    )

    assert response.status_code == 302
    user = User.objects.get(username="created_teacher")
    assert user.role == ROLE_DOCENTE
    assert user.is_staff is False
    assert user.has_usable_password()


@pytest.mark.django_db
def test_system_administrator_cannot_create_user_without_role(
    client, make_user, roles_ready
):
    admin_user = make_user("system_admin_no_role", ROLE_ADMINISTRADOR_SISTEMA)
    client.force_login(admin_user)
    data = valid_creation_data("created_no_role", "")
    data["_save"] = "Guardar"

    response = client.post(reverse("admin:accounts_user_add"), data)

    assert response.status_code == 200
    assert not User.objects.filter(username="created_no_role").exists()
    assert "Seleccione un rol." in response.content.decode()


@pytest.mark.django_db
def test_system_administrator_can_change_user_role(
    client, make_user, roles_ready
):
    admin_user = make_user("system_admin_change", ROLE_ADMINISTRADOR_SISTEMA)
    user = make_user("change_teacher", ROLE_DOCENTE)
    client.force_login(admin_user)

    response = client.post(
        reverse("admin:accounts_user_change", args=[user.pk]),
        {
            "username": user.username,
            "first_name": user.first_name,
            "last_name": user.last_name,
            "email": user.email,
            "role": ROLE_DIRECCION,
            "is_active": "on",
            "_save": "Guardar",
        },
    )

    assert response.status_code == 302
    user.refresh_from_db()
    assert user.role == ROLE_DIRECCION
    assert list(user.groups.values_list("name", flat=True)) == [ROLE_DIRECCION]


@pytest.mark.django_db
def test_assigning_system_administrator_role_sets_is_staff(
    client, make_user, roles_ready
):
    admin_user = make_user("system_admin_assign", ROLE_ADMINISTRADOR_SISTEMA)
    user = make_user("new_system_admin", ROLE_DOCENTE)
    client.force_login(admin_user)

    response = client.post(
        reverse("admin:accounts_user_change", args=[user.pk]),
        {
            "username": user.username,
            "first_name": user.first_name,
            "last_name": user.last_name,
            "email": user.email,
            "role": ROLE_ADMINISTRADOR_SISTEMA,
            "is_active": "on",
            "_save": "Guardar",
        },
    )

    assert response.status_code == 302
    user.refresh_from_db()
    assert user.is_staff is True


@pytest.mark.django_db
def test_admin_forms_only_expose_the_role_selector(
    client, make_user, roles_ready
):
    admin_user = make_user("system_admin_forms", ROLE_ADMINISTRADOR_SISTEMA)
    user = make_user("forms_teacher", ROLE_DOCENTE)
    client.force_login(admin_user)

    add_response = client.get(reverse("admin:accounts_user_add"))
    change_response = client.get(
        reverse("admin:accounts_user_change", args=[user.pk])
    )

    for response in (add_response, change_response):
        content = response.content.decode()
        assert 'name="role"' in content
        assert 'name="groups"' not in content
        assert 'name="user_permissions"' not in content
        assert 'name="is_superuser"' not in content


@pytest.mark.django_db
def test_system_administrator_cannot_see_or_edit_superuser(
    client, make_user, roles_ready
):
    admin_user = make_user("system_admin_hide_root", ROLE_ADMINISTRADOR_SISTEMA)
    root = User.objects.create_superuser(
        username="root_tecnico",
        password=PASSWORD,
        first_name="Test",
        last_name="User",
    )
    client.force_login(admin_user)

    list_response = client.get(reverse("admin:accounts_user_changelist"))
    edit_response = client.get(
        reverse("admin:accounts_user_change", args=[root.pk])
    )

    assert "root_tecnico" not in list_response.content.decode()
    assert edit_response.status_code == 302


@pytest.mark.django_db
def test_superuser_can_see_technical_superuser(client, roles_ready):
    root = User.objects.create_superuser(
        username="root_tecnico",
        password=PASSWORD,
        first_name="Test",
        last_name="User",
    )
    client.force_login(root)

    response = client.get(reverse("admin:accounts_user_changelist"))

    assert response.status_code == 200
    assert "root_tecnico" in response.content.decode()


@pytest.mark.django_db
def test_system_administrator_cannot_delete_users(
    client, make_user, roles_ready
):
    admin_user = make_user("system_admin_delete", ROLE_ADMINISTRADOR_SISTEMA)
    user = make_user("delete_teacher", ROLE_DOCENTE)
    client.force_login(admin_user)

    response = client.get(
        reverse("admin:accounts_user_delete", args=[user.pk])
    )

    assert response.status_code == 403


@pytest.mark.django_db
def test_system_administrator_cannot_access_group_admin(
    client, make_user, roles_ready
):
    admin_user = make_user("system_admin_group", ROLE_ADMINISTRADOR_SISTEMA)
    client.force_login(admin_user)

    response = client.get("/admin/auth/group/")

    assert response.status_code == 403


@pytest.mark.django_db
def test_non_staff_teacher_is_redirected_from_admin(client, make_user, roles_ready):
    teacher = make_user("teacher_admin", ROLE_DOCENTE)
    client.force_login(teacher)

    response = client.get("/admin/")

    assert response.status_code == 302
