"""Foydalanuvchini tahrirlash uning rollarini sezdirmasdan o'zgartirmasligi kerak."""

from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.test import TestCase, override_settings
from django.urls import reverse

from app.forms import UserUpdateForm
from app.models import Users

from .models import Kursant
from .permissions import GROUP_CHILONZOR, GROUP_MVD
from .roles import assign_role, current_role

User = get_user_model()


@override_settings(PASSWORD_HASHERS=["django.contrib.auth.hashers.MD5PasswordHasher"])
class RoleEditTests(TestCase):
    def edit(self, account, role=None, manager=None, groups=()):
        profile = Users.objects.get(account=account)
        data = {
            "username": account.username,
            "first_name": "Yangi ism",
            "last_name": "Familiya",
            "password": "",
            "role": current_role(account) if role is None else role,
            "manager": manager.pk if manager else "",
            "groups": [group.pk for group in groups],
        }
        form = UserUpdateForm(data, profile=profile, can_manage_roles=True)
        self.assertTrue(form.is_valid(), form.errors)
        form.save()
        return User.objects.get(pk=account.pk)

    def admin_edit(self, account):
        self.client.force_login(User.objects.create_superuser("root"))
        response = self.client.post(
            reverse("admin:auth_user_change", args=[account.pk]),
            {"username": account.username, "first_name": "Yangi ism", "last_name": "",
             "is_active": "on", "role": current_role(account), "manager": ""},
        )
        self.assertEqual(response.status_code, 302)
        return User.objects.get(pk=account.pk)

    def make_multi_role(self):
        account = User.objects.create_user("multi", is_staff=True)
        account.groups.add(Group.objects.get(name=GROUP_MVD), Group.objects.get(name=GROUP_CHILONZOR))
        Kursant.objects.create(user=account.profile)
        return account

    def assert_unchanged(self, account):
        self.assertEqual(account.first_name, "Yangi ism")
        self.assertTrue(account.is_staff)
        self.assertFalse(account.is_superuser)
        self.assertEqual(set(account.groups.values_list("name", flat=True)), {GROUP_MVD, GROUP_CHILONZOR})
        self.assertTrue(Kursant.objects.get(user__account=account).is_active)

    def test_site_form_keeps_rights_when_role_is_unchanged(self):
        self.assert_unchanged(self.edit(self.make_multi_role()))

    def test_admin_panel_keeps_rights_when_role_is_unchanged(self):
        self.assert_unchanged(self.admin_edit(self.make_multi_role()))

    def test_changing_role_still_replaces_old_role(self):
        account = self.edit(self.make_multi_role(), role="apk_kursant")
        self.assertFalse(account.is_staff)
        self.assertFalse(account.groups.exists())
        self.assertEqual(current_role(account), "apk_kursant")

    def test_extra_groups_and_team_can_change_without_changing_role(self):
        admins = [User.objects.create_user(name) for name in ("team1", "team2")]
        for admin in admins:
            assign_role(admin, "chilonzor_02_admin")
        worker = User.objects.create_user("worker")
        assign_role(worker, "chilonzor_oper", admins[0].profile)
        old, new = (Group.objects.create(name=name) for name in ("old_extra", "new_extra"))
        worker.groups.add(old)
        worker = self.edit(worker, manager=admins[1].profile, groups=[new])
        self.assertEqual(current_role(worker), "chilonzor_oper")
        self.assertEqual(worker.profile.chilonzor_manager, admins[1].profile)
        self.assertEqual(set(worker.groups.values_list("name", flat=True)), {"chilonzor_oper", "new_extra"})
