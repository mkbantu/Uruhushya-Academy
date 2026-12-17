# Uruhushya Academy

Uruhushya Academy is a Django web platform for Rwanda's road-law (theory) training. It offers self-paced lessons, quizzes, verification checkpoints, and a completion certificate that can be checked online, so learners who cannot attend fixed classroom sessions can still prepare for the RNP theory test.

> Academic prototype for the Interactive Web Development course, University of Rwanda — College of Science and Technology, School of ICT. Supervisor: Dr. Eric Hitimana.

## Why it exists

Rwanda's September 2026 rules require a road-law training certificate before a candidate can sit the official RNP theory test. Classroom-only attendance excludes many working people, while paper certificates are easy to fake.

Uruhushya Academy keeps the requirement for certified instructors and an ANPAER-accredited partner school, but replaces fixed classroom attendance with verifiable online learning: identity-checked accounts, continuous assessment, random check-ins, and a numbered certificate.

## What is implemented here

- Figma-based public landing page with a database-backed partner section (`core.Partner`).
- Account registration and login: `accounts.Account` is linked to Django's auth user; login accepts email or phone number, and registration creates both records.
- Post-registration dashboard where the learner completes SMS and liveness verification steps.
- Django apps: `core`, `accounts`, `lessons`, `assessment`, `checkins`, `certificates`, `payments`, and `audit`.
- Django admin at `/admin/` and dev media serving for uploaded partner icons/photos.
- A standalone static prototype in `site/` that mirrors the Django pages.
- Figma-derived assets and scoped CSS for the landing and registration pages.

The broader design also covers spaced repetition, randomized quizzes, instructor qualification records, mobile-money payments, and online certificate verification; see `docs/` for the full requirements and design.

## Repository layout

```text
site/                     Static HTML/CSS/JS prototype and Figma-derived assets
Uruhushyacad/             Django project and app code
  Uruhushyacad/           Project settings and root URLconf
  core/                   Landing page, school info, FAQs, partners, contact
  accounts/               User profile, registration, login, verification flows
  lessons/                Learner dashboard and lesson pages
  assessment/             Quiz and quiz-result pages
  checkins/               Verification check-in pages
  certificates/           Certificate and verification pages
  payments/               Payment page
  audit/                  Audit scaffolding
docs/                     Requirements, design, technology stack, and reports
figma file/, figma-plugin/ Design sources and plugin work
```

## Local development

Prerequisites: Python 3 (the `Pipfile` targets Python 3.14) and Django 5.2 or compatible.

```bash
cd Uruhushyacad
python -m pip install django
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Then open:

- `/` — landing page
- `/register/` — create an account
- `/login/` — sign in
- `/dashboard/` — learner dashboard and verification steps
- `/admin/` — Django admin

The development database is SQLite (`Uruhushyacad/db.sqlite3`). Static files are served from `site/assets`, `site/css`, and `site/js`; uploads go to `Uruhushyacad/media/`.

## Checks

```bash
cd Uruhushyacad
python manage.py check
python manage.py test
```

## Documentation

See `docs/01-project-description.md` through `docs/10-rdb-name-reservation.md` for the project description, requirements, use cases, system design, technology stack, development plan, risk strategy, glossary, and technical report.

Figma prototype: <https://www.figma.com/design/APt502z5iYyGzXLgIXOHOV/Uruhushya-Academy-Prototype>

## Status

This is an academic prototype. SMS and liveness steps are currently confirmation actions, and the project uses development settings (`DEBUG=True`, SQLite). Production deployment would need PostgreSQL, environment-based secrets, HTTPS, a real SMS gateway, mobile-money integration, and hardened settings.
