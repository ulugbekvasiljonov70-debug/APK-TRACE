from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.test import TestCase
from django.urls import reverse

User = get_user_model()


class HomeRedirectTests(TestCase):
    def test_anonymous_is_sent_to_login(self):
        response = self.client.get(reverse("app:home"))
        self.assertRedirects(response, f"{reverse('app:login')}?next=/")

    def test_user_without_apk_access_sees_no_access_page(self):
        User.objects.create_user("plain", password="Pass12345!x")
        self.client.login(username="plain", password="Pass12345!x")
        response = self.client.get(reverse("app:home"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "app/no_access.html")

    def test_role_group_member_goes_to_apk_home(self):
        user = User.objects.create_user("mvd", password="Pass12345!x")
        user.groups.add(Group.objects.get(name="MVD"))
        self.client.login(username="mvd", password="Pass12345!x")
        response = self.client.get(reverse("app:home"))
        self.assertRedirects(response, reverse("apk:home"), fetch_redirect_response=False)

    def test_profile_is_created_for_new_account(self):
        user = User.objects.create_user("someone", password="Pass12345!x")
        self.assertTrue(user.profile.pk)


class LanguageSwitchTests(TestCase):
    def test_choice_changes_text_and_survives_logout(self):
        user = User.objects.create_user("til_test")
        self.client.force_login(user)
        self.client.post(reverse("app:set_language"), {"language": "ru"})
        self.assertContains(self.client.get(reverse("app:message_inbox")), "Выйти")
        self.client.post(reverse("app:logout"))
        page = self.client.get(reverse("app:login"))
        self.assertContains(page, 'lang="ru"')
        self.assertContains(page, "Войдите со служебной учётной записью.")

    def test_every_template_text_is_translated(self):
        import re

        from django.conf import settings

        from app.ui_i18n import TRANSLATIONS

        missing = set()
        for folder in ("templates", "apk/templates"):
            for path in (settings.BASE_DIR / folder).rglob("*.html"):
                found = re.findall(r"""\{%\s*t\s+(?:"([^"]*)"|'([^']*)')""", path.read_text(encoding="utf-8"))
                for text in (a or b for a, b in found):
                    if not {"ru", "en"} <= TRANSLATIONS.get(text, {}).keys():
                        missing.add(text)
        self.assertEqual(missing, set())
