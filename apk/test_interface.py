"""Jadval va ish sahifasi qulayliklari: saralash, filtr, ommaviy biriktirish, avtosaqlash."""

from datetime import timedelta

from django.contrib.auth import get_user_model
from django.test import TestCase, override_settings
from django.urls import reverse
from django.utils import timezone

from app.templatetags.ui_i18n import timeago
from app.ui_i18n import translate

from .models import ApkEvent, ApkFinding, ApkSubmission, Kursant
from .roles import assign_role

User = get_user_model()


@override_settings(PASSWORD_HASHERS=["django.contrib.auth.hashers.MD5PasswordHasher"])
class InterfaceTests(TestCase):
    def setUp(self):
        self.admin = User.objects.create_superuser("root")
        self.cadet = User.objects.create_user("cadet")
        Kursant.objects.create(user=self.cadet.profile)
        self.team_admins = [User.objects.create_user(f"team{n}") for n in (1, 2)]
        assign_role(self.team_admins[0], "chilonzor_02_admin")
        assign_role(self.team_admins[1], "chilonzor_03_admin")
        self.worker = User.objects.create_user("worker")
        assign_role(self.worker, "chilonzor_oper")
        self.works = [
            ApkSubmission.objects.create(file_name=name, status=status, assigned_to=self.cadet.profile)
            for name, status in (("b.apk", "sent"), ("a.apk", "sent"), ("c.apk", "in_progress"))
        ]
        ApkFinding.objects.create(submission=self.works[2], kind=ApkFinding.KIND_IP, value="1.2.3.4")
        self.client.force_login(self.admin)

    def names(self, **params):
        response = self.client.get(reverse("apk:submission_list"), params)
        return [item.file_name for item in response.context["submissions"]]

    def bulk(self, works, **extra):
        return self.client.post(reverse("apk:bulk_assign_review"), {
            "ids": [work.pk for work in works],
            "reviewer": self.worker.profile.pk,
            **extra,
        })

    def test_sorting_and_unknown_sort_key(self):
        self.assertEqual(self.names(tartib="fayl"), ["a.apk", "b.apk", "c.apk"])
        self.assertEqual(self.names(tartib="-fayl"), ["c.apk", "b.apk", "a.apk"])
        self.assertEqual(self.names(tartib="-topilma")[0], "c.apk")
        self.assertEqual(self.names(tartib="password"), ["c.apk", "a.apk", "b.apk"])

    def test_chips_remove_only_their_own_filter(self):
        response = self.client.get(reverse("apk:submission_list"), {"q": "apk", "holat": "sent", "tartib": "fayl"})
        chips = {chip["name"]: chip["url"] for chip in response.context["filter_chips"]}
        self.assertEqual(set(chips), {"q", "holat"})
        self.assertIn("holat=sent", chips["q"])
        self.assertNotIn("q=", chips["q"])
        self.assertContains(response, '<input type="hidden" name="holat" value="sent">')

    def test_bulk_assign_and_partial_failure(self):
        response = self.bulk(self.works, qaytish="works")
        self.assertRedirects(response, reverse("apk:submission_list"))
        self.assertEqual(ApkSubmission.objects.filter(review_assigned_to=self.worker.profile).count(), 2)
        self.works[2].refresh_from_db()
        self.assertIsNone(self.works[2].review_assigned_to)

    def test_bulk_assign_checks_permission_team_and_input(self):
        for account in (self.cadet, self.worker, self.team_admins[1]):
            self.client.force_login(account)
            self.bulk(self.works)
        self.client.force_login(self.team_admins[0])
        self.client.post(reverse("apk:bulk_assign_review"), {"ids": ["x", "9" * 20], "reviewer": "1"})
        self.assertFalse(ApkSubmission.objects.filter(review_assigned_to__isnull=False).exists())
        self.bulk(self.works[:1])
        self.assertEqual(ApkSubmission.objects.filter(review_assigned_to__isnull=False).count(), 1)

    def test_note_autosave_keeps_one_history_entry(self):
        self.client.force_login(self.cadet)
        headers = {"X-Requested-With": "XMLHttpRequest"}
        url = reverse("apk:analysis_note", args=[self.works[2].pk])
        for text in ("bir", "bir ikki"):
            response = self.client.post(url, {"analysis_note": text}, headers=headers)
            self.assertEqual(response.json(), {"saved": True})
        events = self.works[2].events.filter(action=ApkEvent.ACTION_ANALYSIS_NOTE)
        self.assertEqual([event.note for event in events], ["bir ikki"])
        url = reverse("apk:analysis_note", args=[self.works[0].pk])
        self.assertEqual(self.client.post(url, {"analysis_note": "x"}, headers=headers).status_code, 403)

    def test_every_status_page_opens_and_checklist_is_for_editor(self):
        for status, _label in ApkSubmission.STATUS_CHOICES:
            ApkSubmission.objects.filter(pk=self.works[2].pk).update(status=status)
            response = self.client.get(reverse("apk:submission_detail", args=[self.works[2].pk]))
            self.assertEqual(response.status_code, 200)
            html = response.content.decode()
            self.assertEqual("work-steps" in html, status != "empty")
            self.assertEqual("send-check" in html, status in ApkSubmission.EDITABLE_STATUSES)

    def test_timeago_and_translations(self):
        now = timezone.now()
        self.assertIn("5 daqiqa oldin", timeago(now - timedelta(minutes=5)))
        self.assertIn("2 kun oldin", timeago(now - timedelta(days=2)))
        self.assertNotIn("oldin", timeago(now - timedelta(days=60)))
        self.assertEqual(timeago(None), "-")
        self.assertEqual(translate("Olindi", language="ru"), "Взято")
