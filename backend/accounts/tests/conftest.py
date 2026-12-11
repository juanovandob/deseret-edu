from io import StringIO

import pytest
from django.core.management import call_command

from accounts.models import User
from accounts.services import assign_role


@pytest.fixture
def roles_ready(db):
    call_command("setup_roles", stdout=StringIO())


@pytest.fixture
def make_user():
    def create_user(username, role=None):
        user = User.objects.create_user(
            username=username,
            password="Contrasena-Segura-123",
            first_name="Test",
            last_name="User",
        )
        if role:
            assign_role(user, role)
        return user

    return create_user
