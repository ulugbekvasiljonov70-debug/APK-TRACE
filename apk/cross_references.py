"""Shared finding values and related APK summaries, without widening work access."""

from django.db.models import Count, Exists, F, OuterRef, Q, Window
from django.db.models.functions import RowNumber
from django.urls import reverse

from .models import ApkEvent, ApkFinding, ApkSubmission
from .permissions import (
    GROUP_CHILONZOR,
    GROUP_CHILONZOR_01_ADMIN,
    GROUP_CHILONZOR_02_ADMIN,
    GROUP_CHILONZOR_03_ADMIN,
    GROUP_CHILONZOR_HUB,
    GROUP_CHILONZOR_OPER,
)

PREVIEW_LIMIT = 10


def _openable_ids(user, profile, submission_ids):
    """Match the detail view's current and historical review access in one query."""
    if user.is_staff:
        return submission_ids
    groups = {name.casefold() for name in user.groups.values_list("name", flat=True)}
    if GROUP_CHILONZOR_01_ADMIN.casefold() in groups:
        return submission_ids
    events = ApkEvent.objects.filter(submission_id=OuterRef("pk"))
    findings = ApkFinding.objects.filter(submission_id=OuterRef("pk"))
    if groups.intersection({GROUP_CHILONZOR_02_ADMIN.casefold(), GROUP_CHILONZOR_03_ADMIN.casefold()}):
        condition = (
            Q(status=ApkSubmission.STATUS_SENT, review_assigned_to__isnull=True)
            | Q(review_assigned_to__chilonzor_manager=profile)
            | Q(reviewed_by__chilonzor_manager=profile)
            | Exists(events.filter(review_assignee__chilonzor_manager=profile))
            | Exists(events.filter(actor__chilonzor_manager=profile))
            | Exists(findings.filter(added_by__chilonzor_manager=profile))
        )
    elif groups.intersection({GROUP_CHILONZOR.casefold(), GROUP_CHILONZOR_OPER.casefold(), GROUP_CHILONZOR_HUB.casefold()}):
        condition = (
            Q(review_assigned_to=profile)
            | Q(reviewed_by=profile)
            | Exists(events.filter(review_assignee=profile))
            | Exists(events.filter(actor=profile))
            | Exists(findings.filter(added_by=profile))
        )
    else:
        return submission_ids
    return set(
        ApkSubmission.objects.filter(pk__in=submission_ids)
        .filter(condition)
        .values_list("pk", flat=True)
    )


def finding_matches(submission, values_by_kind, user, profile):
    """Exact, kind-aware matches; exclude this APK and bound the displayed rows per value."""
    condition = Q(pk__in=[])
    for kind, values in values_by_kind.items():
        if values and kind in dict(ApkFinding.KIND_CHOICES):
            condition |= Q(kind=kind, value__in=set(values))
    matches = ApkFinding.objects.filter(condition).exclude(submission_id=submission.pk)
    counts = {
        (row["kind"], row["value"]): row["count"]
        for row in matches.order_by().values("kind", "value")
        .annotate(count=Count("submission", distinct=True))
    }
    if not counts:
        return []

    # Fetch at most PREVIEW_LIMIT rows per value, even for very common indicators.
    rows = list(
        matches.annotate(
            match_position=Window(
                expression=RowNumber(),
                partition_by=[F("kind"), F("value")],
                order_by=F("submission_id").desc(),
            )
        )
        .filter(match_position__lte=PREVIEW_LIMIT)
        .select_related("submission")
        .order_by("kind", "value", "-submission_id")
    )
    openable = _openable_ids(user, profile, {row.submission_id for row in rows})
    groups = {}
    for row in rows:
        other = row.submission
        key = (row.kind, row.value)
        group = groups.setdefault(key, {
            "kind": row.kind,
            "label": dict(ApkFinding.KIND_CHOICES)[row.kind],
            "value": row.value,
            "count": counts[key],
            "submissions": [],
        })
        group["submissions"].append({
            "pk": other.pk,
            "file_name": other.file_name,
            "status_label": other.status_label,
            "status_color": other.status_color,
            "url": reverse("apk:submission_detail", args=[other.pk]) if other.pk in openable else "",
        })
    for group in groups.values():
        group["remaining"] = group["count"] - len(group["submissions"])
    return list(groups.values())
