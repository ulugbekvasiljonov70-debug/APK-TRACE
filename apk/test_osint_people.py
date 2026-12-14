"""OSINT kursant aniqlangan shaxs ma'lumotini yuborishi va uni kim ko'ra olishi."""

import shutil
import tempfile

from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from django.urls import reverse

from .models import Kursant, OsintPerson
from .permissions import GROUP_CHILONZOR_OPER

User = get_user_model()
PNG = b"\x89PNG\r\n\x1a\n" + b"0" * 20


class OsintPersonTests(TestCase):
    def setUp(self):
        media = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, media, True)
        override = override_settings(MEDIA_ROOT=media)
        override.enable()
        self.addCleanup(override.disable)
        self.student = self.make_student("osint_a")
        self.other = self.make_student("osint_b")
        self.apk = self.make_student("apk_a", Kursant.TYPE_APK)
        self.oper = User.objects.create_user("oper")
        self.oper.groups.add(Group.objects.get(name=GROUP_CHILONZOR_OPER))

    def make_student(self, name, kind=Kursant.TYPE_OSINT):
        account = User.objects.create_user(name)
        Kursant.objects.create(user=account.profile, kind=kind)
        return account

    def send(self, account=None, **changes):
        self.client.force_login(account or self.student)
        data = {
            "photo": SimpleUploadedFile("ism familiya.png", PNG),
            "phone": "+998 90 123 45 67",
            "telegram_id": "5907562354",
            "personal_info": "Test shaxs",
        }
        data.update(changes)
        return self.client.post(reverse("apk:osint_person_create"), data)

    def test_student_sends_and_photo_is_private(self):
        self.assertRedirects(self.send(), reverse("apk:osint_tasks"))
        person = OsintPerson.objects.get()
        self.assertEqual(person.student, self.student.profile)
        self.assertNotIn("ism", person.photo.name)
        photo = reverse("apk:osint_person_photo", args=[person.pk])
        page = reverse("apk:osint_tasks")
        for account, status in ((self.student, 200), (self.oper, 200), (self.other, 404), (self.apk, 404)):
            self.client.force_login(account)
            response = self.client.get(photo)
            self.assertEqual(response.status_code, status, account.username)
            if status == 200:
                self.assertEqual(response["Content-Type"], "image/png")
                self.assertEqual(b"".join(response.streaming_content), PNG)
                self.assertContains(self.client.get(page), "5907562354")
            elif account != self.apk:
                self.assertNotContains(self.client.get(page), "Test shaxs")
        self.client.logout()
        self.assertEqual(self.client.get(photo).status_code, 302)

    def test_only_osint_student_can_send(self):
        for account in (self.oper, self.apk):
            self.send(account)
        self.assertFalse(OsintPerson.objects.exists())

    def test_form_is_shown_only_to_student(self):
        for account, shown in ((self.student, True), (self.oper, False)):
            self.client.force_login(account)
            response = self.client.get(reverse("apk:osint_tasks"))
            self.assertEqual('id="person-form"' in response.content.decode(), shown)

    def test_bad_input_is_rejected_and_text_is_kept(self):
        cases = (
            {"photo": SimpleUploadedFile("x.png", b"<script>alert(1)</script>")},
            {"photo": SimpleUploadedFile("x.html", PNG)},
            {"phone": "telefon"},
            {"phone": "", "telegram_id": ""},
            {"personal_info": ""},
            {"photo": SimpleUploadedFile("x.png", PNG + b"0" * (10 * 1024 * 1024))},
        )
        for changes in cases:
            with self.subTest(changes=list(changes)):
                response = self.send(**changes)
                self.assertEqual(response.status_code, 200)
                self.assertTrue(response.context["person_form"].errors)
        self.assertFalse(OsintPerson.objects.exists())

    def test_photo_is_optional(self):
        self.send(photo="", phone="")
        person = OsintPerson.objects.get()
        self.assertFalse(person.photo)
        self.assertEqual(
            self.client.get(reverse("apk:osint_person_photo", args=[person.pk])).status_code, 404
        )
