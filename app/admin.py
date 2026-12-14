from django import forms
from django.contrib import admin
from django.contrib.auth import get_user_model
from django.contrib.auth.admin import UserAdmin as DjangoUserAdmin
from django.contrib.auth.forms import AdminUserCreationForm, UserChangeForm

from apk.roles import ROLE_CHOICES, ROLE_LABELS, current_role, team_admin_queryset, update_role

from .models import AdminMessage, LoginBlock, Users

User = get_user_model()


try:
    admin.site.unregister(User)
except admin.sites.NotRegistered:
    pass


class RoleFieldsMixin(forms.Form):
    """Bitta "Rol" tanlovi: guruhlar, admin huquqi, kursant yozuvi va jamoa avtomatik sozlanadi."""

    role = forms.ChoiceField(
        label="Rol", choices=ROLE_CHOICES, required=False,
        help_text="Tanlangan rolga kerakli guruh, admin huquqi va kursant yozuvi avtomatik beriladi.",
    )
    manager = forms.ModelChoiceField(
        label="Jamoa admini", queryset=Users.objects.none(), required=False,
        help_text="Faqat Chilonzor Oper / Hub xodimi uchun. Bo'sh qolsa, jamoaning birinchi admini olinadi.",
    )

    def init_role_fields(self, account=None):
        self.fields["manager"].queryset = team_admin_queryset()
        self.fields["manager"].label_from_instance = lambda profile: f"{profile} ({profile.account.username})"
        if account is not None and account.pk:
            self.fields["role"].initial = current_role(account)
            profile = getattr(account, "profile", None)
            self.fields["manager"].initial = profile.chilonzor_manager_id if profile else None


class UserAddForm(RoleFieldsMixin, AdminUserCreationForm):
    first_name = forms.CharField(label="Ism", max_length=150)
    last_name = forms.CharField(label="Familiya", max_length=150, required=False)

    class Meta(AdminUserCreationForm.Meta):
        fields = ("username", "first_name", "last_name")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.init_role_fields()


class UserEditForm(RoleFieldsMixin, UserChangeForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.init_role_fields(self.instance)


@admin.register(User)
class CustomUserAdmin(DjangoUserAdmin):
    add_form = UserAddForm
    form = UserEditForm
    # hammasi bitta sahifada (Jazzmin bo'limlarni tablarga ajratadi) va "avval login, keyin qolgani" yozuvisiz
    add_form_template = "admin/change_form.html"
    add_fieldsets = (
        (None, {"classes": ("wide",),
                "fields": ("username", "first_name", "last_name", "password1", "password2", "role", "manager")}),
    )
    fieldsets = (
        (None, {"fields": ("username", "password")}),
        ("Shaxsiy ma'lumot", {"fields": ("first_name", "last_name")}),
        ("Rol", {"fields": ("role", "manager"),
                 "description": "Rolni shu yerdan almashtiring — guruhlar va admin huquqi avtomatik yangilanadi."}),
        ("Holat", {"fields": ("is_active", "last_login", "date_joined")}),
    )
    readonly_fields = ("last_login", "date_joined")
    list_display = ("username", "first_name", "last_name", "role_label", "is_active")
    list_filter = ("is_staff", "is_active", "groups")

    @admin.display(description="Rol")
    def role_label(self, obj):
        return ROLE_LABELS.get(current_role(obj), "—").split(" — ")[0]

    def save_related(self, request, form, formsets, change):
        super().save_related(request, form, formsets, change)
        # rol faqat tanlov o'zgarganda qayta qo'llanadi
        update_role(form.instance, form.cleaned_data.get("role") or "", form.cleaned_data.get("manager"))


@admin.register(Users)
class UsersAdmin(admin.ModelAdmin):
    list_display = ("account", "first_name", "last_name", "chilonzor_manager", "created_at")
    search_fields = ("account__username", "first_name", "last_name")
    ordering = ("first_name",)


@admin.register(AdminMessage)
class AdminMessageAdmin(admin.ModelAdmin):
    list_display = ("sender", "recipient", "is_system", "attachment_kind", "created_at")
    list_filter = ("is_system", "attachment_kind")
    search_fields = ("body", "sender__first_name", "recipient__first_name")


@admin.register(LoginBlock)
class LoginBlockAdmin(admin.ModelAdmin):
    list_display = ("source_ip", "failed_attempts", "last_attempt_at", "blocked_until", "last_username")
    search_fields = ("source_ip", "last_username")
