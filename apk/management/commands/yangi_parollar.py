"""Hamma hisobga yangi tasodifiy parol qo'yadi va LOGIN_PAROLLAR.txt fayliga yozadi.

    python manage.py yangi_parollar --tasdiqlayman

Eski parollar ishlamay qoladi. Oldin bazaning zaxira nusxasi backups papkasiga olinadi.
"""
import secrets
import sqlite3
from pathlib import Path

from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django.utils import timezone

from apk.roles import ROLE_LABELS, current_role

# Adashtiradigan belgilar (0/O, 1/l/I) yo'q.
LETTERS = "abcdefghjkmnpqrstuvwxyzABCDEFGHJKMNPQRSTUVWXYZ23456789"


def make_password():
    return "-".join("".join(secrets.choice(LETTERS) for _ in range(4)) for _ in range(3))


class Command(BaseCommand):
    help = "Hamma hisobga yangi parol qo'yib, LOGIN_PAROLLAR.txt ga yozadi."

    def add_arguments(self, parser):
        parser.add_argument("--tasdiqlayman", action="store_true", help="Eski parollar ishlamay qolishiga roziman")

    def handle(self, *args, **options):
        if not options["tasdiqlayman"]:
            raise CommandError("Eski parollar ishlamay qoladi. Rozi bo'lsangiz, --tasdiqlayman qo'shing.")
        stamp = timezone.localtime().strftime("%Y%m%d_%H%M%S")
        backup = Path(settings.BASE_DIR) / "backups" / f"parol_oldidan_{stamp}.sqlite3"
        backup.parent.mkdir(exist_ok=True)
        source = sqlite3.connect(settings.DATABASES["default"]["NAME"])
        target = sqlite3.connect(backup)
        with target:
            source.backup(target)
        source.close()
        target.close()

        rows = []
        path = Path(settings.BASE_DIR) / "LOGIN_PAROLLAR.txt"
        # Fayl yozilmasa, parollar ham o'zgarmaydi: ikkalasi bitta tranzaksiyada.
        with transaction.atomic():
            for account in get_user_model().objects.order_by("-is_staff", "username"):
                password = make_password()
                account.set_password(password)
                account.save(update_fields=["password"])
                role = ROLE_LABELS.get(current_role(account), "").split(" — ")[0] if current_role(account) else "Rolsiz"
                state = "" if account.is_active else " (o'chirilgan)"
                rows.append((account.username, password, role + state, account.get_full_name()))
            width = max((len(row[0]) for row in rows), default=5) + 2
            lines = [
                "RAQAMLI QALQON - LOGIN VA PAROLLAR",
                f"Yaratilgan: {timezone.localtime():%d.%m.%Y %H:%M}    Hisoblar: {len(rows)}",
                "Bu fayl maxfiy: hech kimga yubormang va internetga yuklamang.",
                "",
                f"{'LOGIN':<{width}}{'PAROL':<17}{'ROL':<42}ISM",
                "-" * (width + 75),
            ]
            lines += [f"{u:<{width}}{p:<17}{r:<42}{n}" for u, p, r, n in rows]
            path.write_text("\n".join(lines) + "\n", encoding="utf-8-sig")
        self.stdout.write(f"{len(rows)} ta parol yangilandi. Fayl: {path.name}. Zaxira: {backup.name}")
