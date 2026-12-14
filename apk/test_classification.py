"""APK classification and empty-work flows, using an isolated test database."""

from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.test import Client, TestCase, override_settings
from django.urls import reverse

from app.models import AdminMessage, Users

from . import workflow
from .dashboard_data import build_dashboard_context
from .models import ApkEvent, ApkFinding, ApkSubmission, Kursant
from .permissions import GROUP_CHILONZOR, GROUP_MVD


@override_settings(PASSWORD_HASHERS=["django.contrib.auth.hashers.MD5PasswordHasher"])
class ApkClassificationTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        User = get_user_model()
        cls.owner = User.objects.create_user("type_owner")
        cls.other = User.objects.create_user("type_other")
        cls.admin = User.objects.create_user("type_admin", is_staff=True)
        cls.mvd = User.objects.create_user("type_mvd")
        cls.reviewer = User.objects.create_user("type_reviewer")
        cls.outsider = User.objects.create_user("type_outsider")
        cls.osint = User.objects.create_user("type_osint")
        cls.owner_profile = Users.objects.get(account=cls.owner)
        cls.other_profile = Users.objects.get(account=cls.other)
        Kursant.objects.create(user=cls.owner_profile)
        Kursant.objects.create(user=cls.other_profile)
        Kursant.objects.create(user=Users.objects.get(account=cls.osint), kind=Kursant.TYPE_OSINT)
        cls.mvd.groups.add(Group.objects.get(name=GROUP_MVD))
        cls.reviewer.groups.add(Group.objects.get(name=GROUP_CHILONZOR))
        # No real APK or file is created, opened, or deleted by these tests.
        cls.work = ApkSubmission.objects.create(file_name="classification.apk", file="apk/preserved.apk")
        cls.new_work = ApkSubmission.objects.create(file_name="available.apk")
        workflow.record_received(cls.work)

    def setUp(self):
        self.client.force_login(self.owner)

    def action(self, name, data=None, work=None, **kwargs):
        return self.client.post(reverse(f"apk:{name}", args=[(work or self.work).pk]), data or {}, **kwargs)

    def refresh(self):
        self.work.refresh_from_db()
        return self.work

    def claim(self):
        self.action("submission_claim")

    def classify(self, value="spyware"):
        return self.action("submission_apk_type", {"apk_type": value})

    def test_type_selector_requires_claim_and_lists_all_types(self):
        url = reverse("apk:submission_detail", args=[self.work.pk])
        self.assertNotContains(self.client.get(url), 'name="apk_type"')
        self.claim()
        response = self.client.get(url)
        self.assertContains(response, 'name="apk_type"')
        self.assertContains(response, "Bu bo'sh")
        for code, _label in ApkSubmission.APK_TYPE_CHOICES:
            self.assertContains(response, f'value="{code}"')

    def test_owner_selects_changes_and_audits_type(self):
        self.claim()
        self.classify()
        self.assertEqual(self.refresh().apk_type, "spyware")
        self.assertEqual(self.work.events.get(action=ApkEvent.ACTION_APK_TYPE).actor, self.owner_profile)
        self.classify()
        self.assertEqual(self.work.events.filter(action=ApkEvent.ACTION_APK_TYPE).count(), 1)
        self.classify("rat")
        self.assertEqual(self.refresh().apk_type, "rat")
        self.assertEqual(self.work.events.filter(action=ApkEvent.ACTION_APK_TYPE).count(), 2)

    def test_invalid_types_and_unclaimed_work_are_rejected(self):
        self.classify()
        self.assertEqual(self.refresh().apk_type, "")
        self.claim()
        for value in ("", "invented", "<script>alert(1)</script>"):
            self.classify(value)
        self.assertEqual(self.refresh().apk_type, "")
        self.assertFalse(self.work.events.filter(action=ApkEvent.ACTION_APK_TYPE).exists())

    def test_other_users_cannot_change_owner_work(self):
        self.claim()
        for account in (self.other, self.mvd, self.reviewer, self.outsider, self.osint):
            with self.subTest(account=account.username):
                self.client.force_login(account)
                self.classify()
                self.action("submission_mark_empty")
                self.assertEqual(self.refresh().status, ApkSubmission.STATUS_IN_PROGRESS)
                self.assertEqual(self.work.apk_type, "")

    def test_sending_requires_both_type_and_findings(self):
        self.claim()
        self.classify()
        self.action("submission_send")
        self.assertEqual(self.refresh().status, ApkSubmission.STATUS_IN_PROGRESS)
        self.work.apk_type = ""
        self.work.save(update_fields=["apk_type"])
        self.action("finding_add", {"ip_values": "203.0.113.9"})
        self.action("submission_send")
        self.assertEqual(self.refresh().status, ApkSubmission.STATUS_IN_PROGRESS)
        self.classify("bank_troyan")
        self.action("submission_send")
        self.assertEqual(self.refresh().status, ApkSubmission.STATUS_SENT)
        self.assertIsNotNone(self.work.sent_at)
        self.assertEqual(self.work.findings.count(), 1)

    def test_final_and_new_states_cannot_be_marked_empty_or_reclassified(self):
        self.claim()
        for state in (ApkSubmission.STATUS_NEW, ApkSubmission.STATUS_SENT, ApkSubmission.STATUS_ACCEPTED, ApkSubmission.STATUS_EMPTY):
            with self.subTest(state=state):
                self.work.status = state
                self.work.save(update_fields=["status"])
                self.classify()
                self.action("submission_mark_empty")
                self.assertEqual(self.refresh().status, state)
                self.assertEqual(self.work.apk_type, "")

    def test_empty_action_moves_work_and_preserves_data(self):
        self.claim()
        self.classify()
        self.action("finding_add", {"domain_values": "example.org"})
        self.action("analysis_note", {"analysis_note": "Saved analysis"})
        before_file = self.refresh().file.name
        before_claim = self.work.claimed_at
        response = self.action("submission_mark_empty")
        self.assertRedirects(response, reverse("apk:empty_list"))
        self.assertEqual(self.refresh().status, ApkSubmission.STATUS_EMPTY)
        self.assertEqual(self.work.assigned_to, self.owner_profile)
        self.assertEqual(self.work.claimed_at, before_claim)
        self.assertEqual(self.work.file.name, before_file)
        self.assertEqual(self.work.apk_type, "spyware")
        self.assertEqual(self.work.analysis_note, "Saved analysis")
        self.assertEqual(self.work.findings.count(), 1)
        self.assertIsNone(self.work.score)
        self.assertTrue(self.work.events.filter(action=ApkEvent.ACTION_RECEIVED).exists())
        self.assertEqual(self.work.events.get(action=ApkEvent.ACTION_MARKED_EMPTY).actor, self.owner_profile)
        normal = self.client.get(reverse("apk:submission_list"))
        empty = self.client.get(reverse("apk:empty_list"))
        self.assertNotContains(normal, "classification.apk")
        self.assertContains(normal, "available.apk")
        self.assertContains(empty, "classification.apk")
        self.assertNotContains(empty, "available.apk")
        self.assertEqual(normal.context["empty_count"], 1)

    def test_empty_work_needs_neither_type_nor_findings(self):
        self.claim()
        self.action("submission_mark_empty")
        self.assertEqual(self.refresh().status, ApkSubmission.STATUS_EMPTY)
        self.assertEqual(self.work.apk_type, "")
        self.assertFalse(self.work.findings.exists())
        self.action("finding_add", {"ip_values": "203.0.113.9"})
        self.action("submission_send")
        self.action("submission_release")
        self.classify()
        self.assertEqual(self.refresh().status, ApkSubmission.STATUS_EMPTY)
        self.assertFalse(self.work.findings.exists())
        self.assertFalse(AdminMessage.objects.exists())

    def test_returned_work_can_be_marked_empty(self):
        self.claim()
        self.work.status = ApkSubmission.STATUS_RETURNED
        self.work.return_count = 1
        self.work.save(update_fields=["status", "return_count"])
        self.action("submission_mark_empty")
        self.assertEqual(self.refresh().status, ApkSubmission.STATUS_EMPTY)
        self.assertEqual(self.work.return_count, 1)

    def test_owner_can_restore_empty_work(self):
        self.claim()
        self.classify()
        self.action("submission_mark_empty")
        detail = self.client.get(reverse("apk:submission_detail", args=[self.work.pk]))
        self.assertContains(detail, reverse("apk:submission_restore_empty", args=[self.work.pk]))
        self.assertNotContains(detail, 'name="apk_type"')
        self.action("submission_restore_empty")
        self.assertEqual(self.refresh().status, ApkSubmission.STATUS_IN_PROGRESS)
        self.assertEqual(self.work.apk_type, "spyware")
        self.assertEqual(self.work.assigned_to, self.owner_profile)
        self.assertTrue(self.work.events.filter(action=ApkEvent.ACTION_EMPTY_RESTORED).exists())
        self.assertContains(self.client.get(reverse("apk:submission_list")), "classification.apk")
        self.assertNotContains(self.client.get(reverse("apk:empty_list")), "classification.apk")

    def restored_status_after(self, *actions):
        self.claim()
        for action in actions:
            workflow._log(self.work, self.owner_profile, action)
        self.action("submission_mark_empty")
        self.action("submission_restore_empty")
        return self.refresh().status

    def test_returned_work_is_restored_as_returned(self):
        self.assertEqual(
            self.restored_status_after(ApkEvent.ACTION_SENT, ApkEvent.ACTION_RETURNED, ApkEvent.ACTION_ANALYSIS_NOTE),
            ApkSubmission.STATUS_RETURNED,
        )

    def test_old_return_is_ignored_after_work_is_claimed_again(self):
        self.assertEqual(
            self.restored_status_after(ApkEvent.ACTION_RETURNED, ApkEvent.ACTION_RELEASED, ApkEvent.ACTION_CLAIMED),
            ApkSubmission.STATUS_IN_PROGRESS,
        )

    def test_other_kursant_cannot_restore_but_admin_can(self):
        self.claim()
        self.action("submission_mark_empty")
        self.client.force_login(self.other)
        self.action("submission_restore_empty")
        self.assertEqual(self.refresh().status, ApkSubmission.STATUS_EMPTY)
        self.client.force_login(self.admin)
        self.action("submission_restore_empty")
        self.assertEqual(self.refresh().status, ApkSubmission.STATUS_IN_PROGRESS)

    def test_admin_can_restore_orphaned_empty_work_as_new(self):
        self.work.status = ApkSubmission.STATUS_EMPTY
        self.work.save(update_fields=["status"])
        self.client.force_login(self.admin)
        self.action("submission_restore_empty")
        self.assertEqual(self.refresh().status, ApkSubmission.STATUS_NEW)
        self.assertIsNone(self.work.assigned_to)

    def test_type_filter_and_labels_match_saved_data(self):
        self.claim()
        self.classify("rat")
        url = reverse("apk:submission_list")
        response = self.client.get(url, {"tur": "rat"})
        self.assertContains(response, "classification.apk")
        self.assertNotContains(response, "available.apk")
        self.assertEqual(response.context["result_count"], 1)
        self.assertContains(response, self.refresh().apk_type_label)
        self.assertNotContains(self.client.get(url, {"tur": "spyware"}), "classification.apk")

    def test_empty_list_supports_search_and_ownership_and_ignores_other_status(self):
        self.claim()
        self.action("submission_mark_empty")
        self.new_work.status = ApkSubmission.STATUS_EMPTY
        self.new_work.assigned_to = self.other_profile
        self.new_work.save(update_fields=["status", "assigned_to"])
        url = reverse("apk:empty_list")
        response = self.client.get(url, {"kim": "mening"})
        self.assertContains(response, "classification.apk")
        self.assertNotContains(response, "available.apk")
        self.assertEqual(response.context["result_count"], 1)
        self.assertEqual(self.client.get(url, {"q": "classification"}).context["result_count"], 1)
        self.assertEqual(self.client.get(url, {"kim": "bosh", "holat": "new"}).context["result_count"], 2)

    def test_empty_list_respects_existing_role_visibility(self):
        self.claim()
        self.action("submission_mark_empty")
        url = reverse("apk:empty_list")
        for account in (self.admin, self.mvd, self.other):
            self.client.force_login(account)
            self.assertContains(self.client.get(url), "classification.apk")
        self.client.force_login(self.reviewer)
        self.assertNotContains(self.client.get(url), "classification.apk")
        for account in (self.outsider, self.osint):
            self.client.force_login(account)
            self.assertEqual(self.client.get(url).status_code, 302)
        self.client.logout()
        self.assertEqual(self.client.get(url).status_code, 302)

    def test_empty_work_is_separate_in_statistics_and_gives_no_score(self):
        self.claim()
        self.action("submission_mark_empty")
        for account in (self.admin, self.mvd, self.owner):
            context = build_dashboard_context(account)
            counts = {row["status"]: row["count"] for row in context["status_rows"]}
            self.assertEqual(counts[ApkSubmission.STATUS_EMPTY], 1)
            self.assertEqual(counts[ApkSubmission.STATUS_ACCEPTED], 0)
            self.client.force_login(account)
            self.assertEqual(self.client.get(reverse("apk:dashboard")).status_code, 200)
        rating = self.client.get(reverse("apk:rating"))
        self.assertEqual(rating.status_code, 200)
        self.assertIsNone(self.refresh().score)

    def test_actions_require_post_authentication_and_csrf(self):
        self.claim()
        for name in ("submission_apk_type", "submission_mark_empty", "submission_restore_empty"):
            url = reverse(f"apk:{name}", args=[self.work.pk])
            self.assertEqual(self.client.get(url).status_code, 405)
            csrf_client = Client(enforce_csrf_checks=True)
            csrf_client.force_login(self.owner)
            self.assertEqual(csrf_client.post(url).status_code, 403)
            self.assertEqual(Client().post(url).status_code, 302)

    def test_missing_work_returns_not_found(self):
        for name in ("submission_apk_type", "submission_mark_empty", "submission_restore_empty"):
            response = self.client.post(reverse(f"apk:{name}", args=[999999]))
            self.assertEqual(response.status_code, 404)
