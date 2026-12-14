"""Har bir rol uchun bittadan foydalanuvchi yaratadi (mavjudlariga tegmaydi).

    python manage.py create_role_users --parol "Kuchli-parol-2026"
    python manage.py create_role_users --prefix test --parol "..."

Login: <prefix>_<rol>, masalan yangi_mvd, yangi_chilonzor_oper. Bunday login bor bo'lsa, o'tkazib yuboriladi.
Oper / Hub xodimi shu buyruq yaratgan 02 / 03 admin jamoasiga biriktiriladi.
"""
from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from django.db import transaction

from apk.roles import ROLE_CHOICES, ROLE_LABELS, assign_role

User = get_user_model()

NAMES = {
    "admin": ("Yangi", "Admin"),
    "mvd": ("Yangi", "MVD"),
    "apk_kursant": ("Yangi", "APK kursant"),
    "osint_kursant": ("Yangi", "OSINT kursant"),
    "chilonzor_01_admin": ("Yangi", "Chilonzor admin 01"),
    "chilonzor_02_admin": ("Yangi", "Chilonzor admin 02"),
    "chilonzor_03_admin": ("Yangi", "Chilonzor admin 03"),
    "chilonzor_oper": ("Yangi", "Chilonzor Oper"),
    "chilonzor_hub": ("Yangi", "Chilonzor Hub"),
    "chilonzor": ("Yangi", "Chilonzor xodimi"),
}
TEAM_OF = {"chilonzor_oper": "chilonzor_02_admin", "chilonzor_hub": "chilonzor_03_admin"}


class Command(BaseCommand):
    help = "Har bir rol uchun bittadan yangi foydalanuvchi yaratadi."

    def add_arguments(self, parser):
        parser.add_argument("--prefix", default="yangi", help="Login boshlanishi (standart: yangi)")
        parser.add_argument("--parol", required=True, help="Hamma yangi hisoblar uchun parol")

    @transaction.atomic
    def handle(self, *args, **options):
        prefix, password = options["prefix"], options["parol"]
        created = {}
        roles = [key for key, _label in ROLE_CHOICES if key]
        for role in sorted(roles, key=lambda r: r in TEAM_OF):        # jamoa adminlari xodimlardan oldin
            username = f"{prefix}_{role}"
            if User.objects.filter(username=username).exists():
                self.stdout.write(f"  {username:<28} bor edi, o'tkazib yuborildi")
                continue
            first, last = NAMES[role]
            account = User.objects.create_user(username=username, password=password, first_name=first, last_name=last)
            manager = created.get(TEAM_OF.get(role))
            assign_role(account, role, manager.profile if manager else None)
            created[role] = account
        self.stdout.write(self.style.SUCCESS(f"Yaratildi: {len(created)} ta foydalanuvchi"))
        for role in roles:
            if role in created:
                self.stdout.write(f"  {created[role].username:<28} {ROLE_LABELS[role]}")
