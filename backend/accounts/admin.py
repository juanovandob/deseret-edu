"""
Django admin for accounts.

Used only by the system administrator to manage accounts. Operational data
(students, enrollments, payments) is never registered here.

Each account has exactly one role. It is chosen with a single select and
applied through accounts.services.assign_role. Groups, user permissions and
the superuser flag are intentionally not editable here.
"""

from django import forms
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as DjangoUserAdmin
from django.contrib.auth.forms import (
    UserChangeForm as DjangoUserChangeForm,
    UserCreationForm as DjangoUserCreationForm,
)
from django.contrib.auth.models import Group
from django.core.exceptions import ValidationError

from .models import User
from .roles import ROLE_CHOICES, validate_role
from .services import assign_role

ROLE_FIELD_CHOICES = [("", "---------")] + list(ROLE_CHOICES)
ROLE_REQUIRED_MESSAGE = "Seleccione un rol."


def clean_role_value(role):
    """Validate a selected role and make sure its group exists."""
    if not role:
        return role
    validate_role(role)
    if not Group.objects.filter(name=role).exists():
        raise ValidationError(
            "El grupo del rol no existe. Ejecute el comando setup_roles."
        )
    return role


class UserCreationForm(DjangoUserCreationForm):
    role = forms.ChoiceField(
        label="Rol",
        choices=ROLE_FIELD_CHOICES,
        error_messages={"required": ROLE_REQUIRED_MESSAGE},
    )

    class Meta(DjangoUserCreationForm.Meta):
        model = User
        fields = ("username", "first_name", "last_name", "email")

    def clean_role(self):
        return clean_role_value(self.cleaned_data.get("role"))


class UserChangeForm(DjangoUserChangeForm):
    role = forms.ChoiceField(
        label="Rol",
        choices=ROLE_FIELD_CHOICES,
        error_messages={"required": ROLE_REQUIRED_MESSAGE},
    )

    class Meta(DjangoUserChangeForm.Meta):
        model = User

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance and self.instance.pk:
            self.initial["role"] = self.instance.role or ""
            # The technical superuser has no role and is exempt.
            self.fields["role"].required = not self.instance.is_superuser

    def clean_role(self):
        return clean_role_value(self.cleaned_data.get("role"))


@admin.register(User)
class UserAdmin(DjangoUserAdmin):
    form = UserChangeForm
    add_form = UserCreationForm

    list_display = ("username", "first_name", "last_name", "email", "role_display", "is_active")
    list_filter = ("is_active", "groups")
    search_fields = ("username", "first_name", "last_name", "email")
    ordering = ("last_name", "first_name")
    filter_horizontal = ()
    # is_staff is derived from the role by assign_role.
    readonly_fields = ("is_staff", "last_login", "date_joined")

    fieldsets = (
        (None, {"fields": ("username", "password")}),
        ("Datos personales", {"fields": ("first_name", "last_name", "email")}),
        ("Acceso", {"fields": ("role", "is_active", "is_staff")}),
        ("Fechas", {"fields": ("last_login", "date_joined")}),
    )
    add_fieldsets = (
        (
            None,
            {
                "classes": ("wide",),
                "fields": (
                    "username",
                    "first_name",
                    "last_name",
                    "email",
                    "role",
                    "password1",
                    "password2",
                ),
            },
        ),
    )

    @admin.display(description="Rol")
    def role_display(self, obj):
        return obj.role or "—"

    def get_queryset(self, request):
        queryset = super().get_queryset(request).prefetch_related("groups")
        # The technical superuser is only visible to superusers.
        if not request.user.is_superuser:
            queryset = queryset.exclude(is_superuser=True)
        return queryset

    def save_model(self, request, obj, form, change):
        super().save_model(request, obj, form, change)
        role = form.cleaned_data.get("role")
        if role:
            assign_role(obj, role)
