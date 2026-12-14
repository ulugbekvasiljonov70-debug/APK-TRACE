from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.db import connection
from django.test import Client, TestCase, override_settings
from django.test.utils import CaptureQueriesContext
from django.urls import reverse

from app.models import Users

from . import workflow
from .cross_references import finding_matches, PREVIEW_LIMIT
from .models import ApkEvent, ApkFinding, ApkSubmission, Kursant
from .permissions import GROUP_CHILONZOR, GROUP_CHILONZOR_02_ADMIN, GROUP_MVD


@override_settings(PASSWORD_HASHERS=["django.contrib.auth.hashers.MD5PasswordHasher"])
class FindingCrossReferenceTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        User = get_user_model()
        cls.owner = User.objects.create_user("match_owner")
        cls.other = User.objects.create_user("match_other")
        cls.reviewer = User.objects.create_user("match_reviewer")
        cls.manager = User.objects.create_user("match_manager")
        cls.mvd = User.objects.create_user("match_mvd")
        cls.outsider = User.objects.create_user("match_outsider")
        cls.admin = User.objects.create_user("match_admin", is_staff=True)
        cls.owner_profile = Users.objects.get(account=cls.owner)
        cls.reviewer_profile = Users.objects.get(account=cls.reviewer)
        cls.manager_profile = Users.objects.get(account=cls.manager)
        cls.reviewer_profile.chilonzor_manager = cls.manager_profile
        cls.reviewer_profile.save(update_fields=["chilonzor_manager"])
        Kursant.objects.create(user=cls.owner_profile)
        Kursant.objects.create(user=Users.objects.get(account=cls.other))
        cls.reviewer.groups.add(Group.objects.get(name=GROUP_CHILONZOR))
        cls.manager.groups.add(Group.objects.get(name=GROUP_CHILONZOR_02_ADMIN))
        cls.mvd.groups.add(Group.objects.get(name=GROUP_MVD))
        cls.work = ApkSubmission.objects.create(
            file_name="current.apk", sha256="a" * 64, assigned_to=cls.owner_profile,
            status=ApkSubmission.STATUS_IN_PROGRESS,
        )
        cls.first = ApkSubmission.objects.create(file_name="first-match.apk", sha256="b" * 64)
        cls.second = ApkSubmission.objects.create(file_name="second-match.apk", sha256="c" * 64)
        cls.unrelated = ApkSubmission.objects.create(file_name="unrelated.apk", sha256="d" * 64)
        for work in (cls.first, cls.second):
            ApkFinding.objects.create(submission=work, kind="ip", value="203.0.113.9")
        ApkFinding.objects.create(submission=cls.first, kind="telegram", value="5907562354")
        ApkFinding.objects.create(submission=cls.first, kind="telegram", value="@salom6233")
        ApkFinding.objects.create(submission=cls.first, kind="domain", value="example.org")
        ApkFinding.objects.create(submission=cls.unrelated, kind="ip", value="203.0.113.90")

    def setUp(self):
        self.client.force_login(self.owner)
        self.url = reverse("apk:finding_matches", args=[self.work.pk])

    def detail(self):
        return self.client.get(reverse("apk:submission_detail", args=[self.work.pk]))

    def test_live_preview_finds_unsaved_values_without_mutations(self):
        before = (ApkSubmission.objects.count(), ApkFinding.objects.count(), ApkEvent.objects.count())
        response = self.client.post(self.url, {"ip_values": "203.0.113.9"})
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data["match_count"], 1)
        self.assertIn("2 ta boshqa APK", data["html"])
        self.assertIn("first-match.apk", data["html"])
        self.assertIn("second-match.apk", data["html"])
        self.assertNotIn("unrelated.apk", data["html"])
        self.assertEqual(before, (ApkSubmission.objects.count(), ApkFinding.objects.count(), ApkEvent.objects.count()))
        self.assertEqual(response["Cache-Control"], "no-store")

    def test_preview_uses_the_save_forms_normalization_and_deduplication(self):
        response = self.client.post(self.url, {
            "telegram_values": "https://t.me/Salom6233\n@SALOM6233\n5907562354",
            "domain_values": "https://EXAMPLE.ORG/path",
        })
        self.assertEqual(response.json()["match_count"], 3)
        self.assertEqual(response.json()["html"].count("<details"), 3)

    def test_current_work_and_values_of_other_kinds_are_excluded(self):
        ApkFinding.objects.create(submission=self.work, kind="telegram", value="123456789")
        response = self.client.post(self.url, {"telegram_values": "123456789", "domain_values": "203.0.113.9"})
        self.assertEqual(response.json()["match_count"], 0)
        self.assertIn("mos qiymat topilmadi", response.json()["html"])

    def test_matches_remain_visible_after_save_and_send_to_assigned_reviewer(self):
        add = reverse("apk:finding_add", args=[self.work.pk])
        self.client.post(add, {"ip_values": "203.0.113.9", "telegram_values": "5907562354"})
        response = self.detail()
        self.assertContains(response, "first-match.apk")
        self.assertContains(response, "second-match.apk")
        self.assertContains(response, "+2 APK")
        self.assertContains(response, 'href="#relatedFindings"')
        workflow.set_apk_type(self.work.pk, self.owner_profile, "spyware")
        workflow.send_to_chilonzor(self.work.pk, self.owner_profile)
        workflow.assign_review(self.work.pk, self.reviewer_profile, Users.objects.get(account=self.admin))
        self.client.force_login(self.reviewer)
        response = self.detail()
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "2 ta boshqa APK")
        self.assertContains(response, "first-match.apk")
        self.assertNotContains(response, 'data-finding-matches-url=')
        # Summaries do not grant access to another employee's work.
        self.assertNotContains(response, f'href="{reverse("apk:submission_detail", args=[self.first.pk])}"')
        self.assertEqual(self.client.get(reverse("apk:submission_detail", args=[self.first.pk])).status_code, 302)

    def test_review_links_follow_current_and_historical_access(self):
        self.first.review_assigned_to = self.reviewer_profile
        self.first.save(update_fields=["review_assigned_to"])
        self.second.reviewed_by = self.reviewer_profile
        self.second.save(update_fields=["reviewed_by"])
        matches = finding_matches(self.work, {"ip": ["203.0.113.9"]}, self.reviewer, self.reviewer_profile)
        self.assertTrue(all(row["url"] for row in matches[0]["submissions"]))
        self.second.reviewed_by = None
        self.second.save(update_fields=["reviewed_by"])
        ApkEvent.objects.create(submission=self.second, action=ApkEvent.ACTION_REVIEW_ASSIGNED, review_assignee=self.reviewer_profile)
        matches = finding_matches(self.work, {"ip": ["203.0.113.9"]}, self.reviewer, self.reviewer_profile)
        self.assertTrue(all(row["url"] for row in matches[0]["submissions"]))

    def test_team_admin_links_match_existing_team_access(self):
        self.first.review_assigned_to = self.reviewer_profile
        self.first.save(update_fields=["review_assigned_to"])
        matches = finding_matches(self.work, {"ip": ["203.0.113.9"]}, self.manager, self.manager_profile)
        links = {item["pk"]: item["url"] for item in matches[0]["submissions"]}
        self.assertTrue(links[self.first.pk])
        self.assertFalse(links[self.second.pk])

    def test_other_users_and_read_only_roles_cannot_probe_work(self):
        for account in (self.other, self.reviewer, self.manager, self.mvd, self.outsider):
            self.client.force_login(account)
            response = self.client.post(self.url, {"ip_values": "203.0.113.9"})
            self.assertEqual(response.status_code, 403, account.username)
            self.assertNotIn("first-match.apk", response.content.decode())

    def test_unclaimed_and_noneditable_work_cannot_be_probed(self):
        for state in (ApkSubmission.STATUS_NEW, ApkSubmission.STATUS_SENT, ApkSubmission.STATUS_ACCEPTED, ApkSubmission.STATUS_EMPTY):
            self.work.status = state
            self.work.save(update_fields=["status"])
            self.assertEqual(self.client.post(self.url, {"ip_values": "203.0.113.9"}).status_code, 403)

    def test_authentication_post_and_csrf_are_required(self):
        self.assertEqual(self.client.get(self.url).status_code, 405)
        self.assertEqual(Client().post(self.url, {"ip_values": "203.0.113.9"}).status_code, 302)
        client = Client(enforce_csrf_checks=True)
        client.force_login(self.owner)
        self.assertEqual(client.post(self.url, {"ip_values": "203.0.113.9"}).status_code, 403)

    def test_invalid_large_and_missing_requests_are_handled(self):
        for data in ({}, {"ip_values": "x" * 30001}, {"telegram_values": "\n".join(str(100000 + i) for i in range(101))}):
            self.assertEqual(self.client.post(self.url, data).status_code, 400)
        self.assertEqual(self.client.post(reverse("apk:finding_matches", args=[999999]), {"ip_values": "203.0.113.9"}).status_code, 404)

    def test_preview_is_html_escaped(self):
        self.first.file_name = '<img src=x onerror="alert(1)">.apk'
        self.first.save(update_fields=["file_name"])
        value = '<script>alert("test")</script>'
        ApkFinding.objects.create(submission=self.first, kind="telegram", value=value)
        html = self.client.post(self.url, {"telegram_values": value}).json()["html"]
        self.assertIn("&lt;script&gt;", html)
        self.assertIn("&lt;img", html)
        self.assertNotIn("<script>", html)
        self.assertNotIn("<img ", html)

    def test_large_match_groups_keep_correct_counts_and_bounded_rows_and_queries(self):
        for i in range(PREVIEW_LIMIT + 3):
            work = ApkSubmission.objects.create(file_name=f"bulk-{i}.apk")
            ApkFinding.objects.create(submission=work, kind="ip", value="203.0.113.9")
        with CaptureQueriesContext(connection) as queries:
            matches = finding_matches(self.work, {"ip": ["203.0.113.9"]}, self.reviewer, self.reviewer_profile)
        self.assertEqual(matches[0]["count"], PREVIEW_LIMIT + 5)
        self.assertEqual(len(matches[0]["submissions"]), PREVIEW_LIMIT)
        self.assertEqual(matches[0]["remaining"], 5)
        self.assertLessEqual(len(queries), 8)

    def test_new_matches_are_reflected_on_the_next_detail_request(self):
        ApkFinding.objects.create(submission=self.work, kind="ip", value="203.0.113.9")
        self.assertContains(self.detail(), "2 ta boshqa APK")
        ApkFinding.objects.create(submission=self.unrelated, kind="ip", value="203.0.113.9")
        self.assertContains(self.detail(), "3 ta boshqa APK")
