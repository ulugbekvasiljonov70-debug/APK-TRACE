# APK TRACE · Raqamli Qalqon (Digital Shield)

**A web platform for investigating suspicious Android APKs: intake, cross-case correlation, quality control, and reporting.**

▶️ **[Watch the demo video](https://youtu.be/LVtjRIAO9hs)**

[![APK TRACE demo](https://img.youtube.com/vi/LVtjRIAO9hs/maxresdefault.jpg)](https://youtu.be/LVtjRIAO9hs)

Built by cadets of the Academy of the Ministry of Internal Affairs of Uzbekistan for cybersecurity analysts, OSINT specialists, and reviewers.

> Fraud APKs spread through Telegram are one of the main cyber-fraud channels in Uzbekistan. Analysts used to track them in chats and spreadsheets. The same file got checked again and again, and links between campaigns went unnoticed. APK TRACE puts the whole workflow in one system.

---

## What it does

| Stage | What happens |
|---|---|
| **1. Intake** | APKs arrive from a Telegram bot through a token-protected REST API. Each file is hashed with **SHA-256**, so duplicates are caught right away and past results are reused. |
| **2. Analysis** | An APK cadet analyses the file in an isolated environment, records the **APK type** (banking trojan, SMS stealer, RAT, phishing, dropper, ransomware, …), and records the **IPs, domains and Telegram IDs** found inside. |
| **3. Correlation** | When an indicator is entered, the system **automatically shows every other APK that uses the same IP, domain or Telegram ID**, so serial campaigns become visible. |
| **4. Review** | Reviewers accept the work or send it back with comments. Every transition is stored in the case history. Accepted work is **scored 1–10**, and cadets are ranked. |
| **5. OSINT** | Operators send Telegram-ID tasks to OSINT cadets. Results come back as structured ID/value pairs. |
| **6. Reporting** | Role-specific dashboards with 7 / 30 / 90-day charts and a **one-click Word (.docx) report** for each period. |

### Other features
- **RBAC with 10 roles**: admin, read-only supervisor, APK cadet, OSINT cadet, team admins (01/02/03), operators, hub reviewers, and staff. Each role sees only what it should.
- **Internal chat** with reactions between team members.
- **Interface in three languages**: Uzbek, Russian and English.
- **Empty-APK handling**: files with nothing to analyse go to a separate list. Nothing is lost, and no score is awarded for them.
- **96 automated tests** covering roles, workflow, correlation, classification and the API.

## Tech stack

- **Backend:** Python 3.11, Django 5.2, REST-style JSON API with hashed client tokens
- **DB:** SQLite (dev) / PostgreSQL (prod)
- **Frontend:** Django templates, vanilla JS, custom CSS design system
- **Reports:** `.docx` generated from scratch (OpenXML), no third-party libraries
- **Deploy:** Docker + Gunicorn + WhiteNoise

## Project structure

```
apk/          APK workflow: models, API, correlation, roles, rating, reports, dashboards
app/          users, chat, security, UI translations, static assets
chilonzor/    Django project settings
templates/    base layout, login, shared pages
```

## Run locally

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py demo_data --parol "your-demo-password"   # optional: demo accounts and cases
python manage.py runserver
```

Run the tests:

```bash
python manage.py test
```

With Docker:

```bash
cp .env.example .env    # then edit the values
docker compose up --build
```

## Note

This is a public showcase version of the code. Real data, user accounts, APK samples, credentials and deployment details are **not** included. The official emblem on the login page is replaced with a neutral shield logo.

## Team

- **Sevil Adizova**: APK analyst
- **Akbarjon Isroiljonov**: backend developer (Django, REST API, RBAC, reports)
- **Ulug'bek Vasiljonov**: OSINT analyst
- Scientific supervisor: Lt. Col. A. A. Iminov
