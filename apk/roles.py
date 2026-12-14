"""Foydalanuvchiga bitta tanlov bilan rol berish.

Tizimda rol uch xil joyda saqlanadi: Django guruhi (MVD, Chilonzor ...), `is_staff` (Admin) va
Kursant yozuvi (APK / OSINT kursant). Chilonzor Oper/Hub xodimi yana jamoa adminiga bog'lanadi.
`assign_role` bularning hammasini birdan to'g'ri sozlaydi - admin panelda alohida-alohida
qo'lda belgilash shart emas.

Modul darajasida faqat oddiy konstantalar: app.forms ham buni import qiladi, apk.permissions esa
app.views orqali app.forms ga bog'langan (aylanma import bo'lmasligi uchun ichkarida import qilinadi).
"""

ROLE_CHOICES = (
    ("", "— Rol berilmagan —"),
    ("admin", "Admin — hamma narsa"),
    ("mvd", "MVD — hammasini ko'radi (faqat o'qish)"),
    ("apk_kursant", "APK kursant"),
    ("osint_kursant", "OSINT kursant"),
    ("chilonzor_01_admin", "Chilonzor admin 01 — barcha jamoalar"),
    ("chilonzor_02_admin", "Chilonzor admin 02 — Oper jamoasi"),
    ("chilonzor_03_admin", "Chilonzor admin 03 — Hub jamoasi"),
    ("chilonzor_oper", "Chilonzor Oper xodimi (admin 02 jamoasi)"),
    ("chilonzor_hub", "Chilonzor Hub xodimi (admin 03 jamoasi)"),
    ("chilonzor", "Chilonzor xodimi (jamoasiz)"),
)
ROLE_LABELS = dict(ROLE_CHOICES)
KURSANT_ROLES = ("apk_kursant", "osint_kursant")
WORKER_ROLES = ("chilonzor_oper", "chilonzor_hub", "chilonzor")


def _role_groups():
    """rol -> unga kerakli guruhlar. Chilonzor adminlari ham Chilonzor guruhida bo'ladi (demo_data bilan bir xil)."""
    from . import permissions as p

    return {
        "mvd": [p.GROUP_MVD],
        "chilonzor_01_admin": [p.GROUP_CHILONZOR_01_ADMIN, p.GROUP_CHILONZOR],
        "chilonzor_02_admin": [p.GROUP_CHILONZOR_02_ADMIN, p.GROUP_CHILONZOR],
        "chilonzor_03_admin": [p.GROUP_CHILONZOR_03_ADMIN, p.GROUP_CHILONZOR],
        "chilonzor_oper": [p.GROUP_CHILONZOR_OPER],
        "chilonzor_hub": [p.GROUP_CHILONZOR_HUB],
        "chilonzor": [p.GROUP_CHILONZOR],
    }


def _team_admin_group(role):
    from . import permissions as p

    return {"chilonzor_oper": p.GROUP_CHILONZOR_02_ADMIN, "chilonzor_hub": p.GROUP_CHILONZOR_03_ADMIN}.get(role)


def team_admin_queryset():
    """Oper/Hub xodimi biriktiriladigan jamoa adminlari (02 va 03)."""
    from app.models import Users

    from . import permissions as p

    return (
        Users.objects.filter(
            account__is_active=True,
            account__groups__name__in=(p.GROUP_CHILONZOR_02_ADMIN, p.GROUP_CHILONZOR_03_ADMIN),
        )
        .select_related("account")
        .distinct()
        .order_by("first_name", "last_name")
    )


def role_groups_names():
    from . import permissions as p

    return set(p.ROLE_GROUPS)


def current_role(account):
    """Hisobning hozirgi roli (ROLE_CHOICES kaliti); aniqlab bo'lmasa ""."""
    if account is None:
        return ""
    if account.is_staff:
        return "admin"
    from .models import Kursant

    kursant = Kursant.objects.filter(user__account=account, is_active=True).first()
    if kursant:
        return "osint_kursant" if kursant.kind == Kursant.TYPE_OSINT else "apk_kursant"
    names = set(account.groups.values_list("name", flat=True))
    for role, groups in _role_groups().items():
        if role.startswith("chilonzor_0") and groups[0] in names:
            return role
    for role in ("mvd", "chilonzor_oper", "chilonzor_hub", "chilonzor"):
        if _role_groups()[role][0] in names:
            return role
    return ""


def assign_role(account, role, manager=None):
    """Rolni qo'llash: admin huquqi, rol guruhlari, kursant yozuvi va jamoa admini.

    Rolga aloqasi yo'q boshqa guruhlar (masalan, ro'yxatdan o'tishdagi jamoa guruhlari) o'zgarmaydi.
    Oper/Hub xodimi uchun `manager` berilmasa, tegishli jamoaning birinchi admini olinadi.
    """
    from django.contrib.auth.models import Group

    from app.models import Users

    from .models import Kursant

    if role not in ROLE_LABELS:
        raise ValueError(f"Noma'lum rol: {role}")
    account.groups.remove(*Group.objects.filter(name__in=role_groups_names()))
    is_admin = role == "admin"
    if account.is_staff != is_admin or account.is_superuser != is_admin:
        account.is_staff = account.is_superuser = is_admin
        account.save(update_fields=["is_staff", "is_superuser"])
    for name in _role_groups().get(role, []):
        group, _created = Group.objects.get_or_create(name=name)
        account.groups.add(group)

    profile, _created = Users.objects.get_or_create(
        account=account,
        defaults={"first_name": account.first_name or account.username, "last_name": account.last_name},
    )
    if role in KURSANT_ROLES:
        kursant, _created = Kursant.objects.get_or_create(user=profile)
        kursant.kind = Kursant.TYPE_OSINT if role == "osint_kursant" else Kursant.TYPE_APK
        kursant.is_active = True
        kursant.save(update_fields=["kind", "is_active"])
    else:
        Kursant.objects.filter(user=profile, is_active=True).update(is_active=False)

    if role in WORKER_ROLES:
        _set_team_manager(profile, role, manager)
    else:
        profile.chilonzor_manager = None
        profile.save(update_fields=["chilonzor_manager"])
    return profile


def update_role(account, role, manager=None):
    """Tahrirlash formasi uchun: rol tanlovi o'zgarmagan bo'lsa, huquqlarga tegmaydi.

    Aks holda faqat ismni o'zgartirish ham adminni superadmin qilib qo'yadi yoki bir nechta
    roli bor foydalanuvchining qolgan rollarini o'chiradi. Jamoa admini baribir yangilanadi.
    """
    if role != current_role(account):
        assign_role(account, role, manager)
    elif role in WORKER_ROLES:
        _set_team_manager(account.profile, role, manager)


def _set_team_manager(profile, role, manager):
    admin_group = _team_admin_group(role)
    if admin_group:
        valid = team_admin_queryset().filter(account__groups__name=admin_group)
        if manager is None or not valid.filter(pk=manager.pk).exists():
            manager = valid.first()
        profile.chilonzor_manager = manager
        profile.save(update_fields=["chilonzor_manager"])
