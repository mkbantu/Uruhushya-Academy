**Course:** Interactive Web Development  
**Institution:** University of Rwanda - College of Science and Technology, School of ICT  
**Year of Study:** Year 2 - Computer Engineering  
**Group Members:**

- Registration Number: 225029152
- Registration Number: 225031794

**Supervisor / Teacher:** Dr. Eric Hitimana  
**Date:** 18 September 2026

# Uruhushya Academy

## Technology Stack Justification

---

## 1. Introduction

This document justifies the technology choices for the **Uruhushya Academy**
platform. The choices balance three things: suitability for
the problem, ease of development and maintenance, and availability of
skills and hosting in Rwanda.

---

## 2. Summary of the Stack

| Layer | Technology | Choice Reason |
| --- | --- | --- |
| **Backend** | Python — **Django** (with Django REST Framework) | Rapid development, batteries included, strong ORM and admin panel. |
| **Frontend** | HTML/CSS/JavaScript (**Django templates** or **React**) | Mobile-friendly, progressively enhanced; either works over the REST API. |
| **Database** | **PostgreSQL** | ACID, JSON support, reliability, Rwanda hosting availability. |
| **Auth** | Django auth + JWT | Secure sessions and API tokens. |
| **Media** | Local disk / object storage | Learner photos, certificate PDFs, and instructor qualification documents (diplomas, teaching certificates). |
| **SMS** | SMS gateway (local provider) | Phone verification and notifications. |
| **Payments** | MTN MoMo / Airtel Money APIs | Reaches Rwandan users without bank cards. |
| **Deployment** | Linux server + nginx + Gunicorn | Lightweight, well documented. |
| **Version control** | Git / GitHub | Team collaboration (2 members), history and review. |

---

## 3. Why Python and Django

1. **Django is "batteries included."** It provides authentication, an
   admin panel, forms, security protections (SQL injection, XSS, CSRF
   protection built in), and an ORM out of the box. This fits a team of two
   students who must also document the project — features we would
   otherwise have to build and secure ourselves.

2. **Rapid development.** The assignment requires a working system in a
   limited time. Django's structure (apps, models, views) maps directly to
   our modules (registration, lessons, quizzes, certificates), reducing
   friction.

3. **Admin panel for free.** The Django admin interface gives the School
   Officer and Administrator dashboards (manage learners, issue
   certificates) almost without extra coding — a major productivity gain.

4. **Big ecosystem and readable code.** Python is one of the most taught
   languages in Rwandan universities, so future maintainers and the
   visiting examiner can understand the code easily.

5. **Security defaults.** Certificate data, national IDs and photos are
   sensitive; Django's security defaults help satisfy our non-functional
   requirements (NFR-03 to NFR-05).

> **Note on FastAPI:** FastAPI would be chosen if the focus were purely a
> high-performance, asynchronous API. Django was selected because the
> project also needs an admin interface, forms and rapid full-stack
> delivery — Django reduces total code. The REST API (Django REST
> Framework) can still serve a React frontend later.

---

## 4. Why PostgreSQL

- Relational data (learners, courses, attempts, certificates) fits
  naturally in tables.
- JSONB columns support flexible quiz options.
- ACID transactions guarantee audit log and certificate integrity (NFR-09).
- Freely available, supported by Rwandan hosting providers, and the
  senior-level database used by many government platforms (including
  Irembo-related systems).

---

## 5. Why a Responsive JavaScript Frontend

- The primary user is a **24/7 worker on a smartphone** (FR-11).
- A responsive design works on Android 5+ and iOS 11+ (NFR-07) without
  building separate native apps.
- Both Django templates and React render well on phones; the decision sits
  with the developers based on time available. For this assignment,
  **Django templates with simple progressive JavaScript** is recommended
  because it arrives sooner and is easier to test; React can be adopted in
  a later phase without replacing the backend.

---

## 6. Why SMS and Mobile Money

- Rwanda's official platforms (Irembo, Bank of Kigali, mobile operators)
  already rely on **USSD/SMS + Mobile Money** as the universal channel.
- Most learners have a phone number but not a bank card, so MTN MoMo and
  Airtel Money are the practical payment channels (FR-38).
- SMS verification is the cheapest way to prove phone ownership (FR-04).

---

## 6bis. Secure Storage of Instructor Qualifications

Because instructors must prove they are certified (secondary + diploma +
teaching certificate, road-law specialisation — see FR-43…FR-49), the media
layer also stores scanned qualification documents. Django's file uploads
plus the PostgreSQL table `instructor_profile` keep the proof, its approval
status and its expiry date together, and only approved (certified) records
unlock teaching duties in the application logic.

---

## 7. Why nginx + Gunicorn on a Linux VPS

- A standard, well-documented deployment used across Rwandan startups.
- Low cost; a small VPS can serve the target of 5,000 concurrent learners
  (NFR-08) with horizontal scaling later.
- nginx handles HTTPS/SSL termination and static files; Gunicorn runs the
  Python application; PostgreSQL runs dedicated.

---

## 8. Alternatives Considered and Rejected

| Alternative | Rejected because |
| --- | --- |
| **Node.js (Express/Nest)** | Doubles the language count (JS frontend + backend) for a two-person team; Django gives the admin panel for free. |
| **Java Spring** | Heavyweight, slower to write for this scope. |
| **PHP (Laravel)** | Viable, but Python is more aligned with the curriculum and easier to audit-grade. |
| **SQLite** | Not adequate for concurrent production use and multiple roles. |
| **NoSQL (MongoDB)** | Quiz/certificate data is strongly relational; joins needed. |
| **Native Android + iOS apps** | Doubles development and maintenance; responsive web reaches everyone. |

---

## 9. Software Tools for the Team

| Tool | Purpose |
| --- | --- |
| Git + GitHub | Version control, two-member collaboration, backups. |
| Visual Studio Code / PyCharm | Development. |
| PostgreSQL tooling (pgAdmin) | Database administration. |
| Postman / curl | API testing. |
| PlantUML / Mermaid / draw.io | Diagrams for this documentation. |
| Trello / GitHub Projects | Task tracking for the two members. |

---

## 10. Traceability

- **Python/Django** → NFR-11 (maintainability), NFR-09 (integrity),
  NFR-03/04 (security).
- **PostgreSQL** → NFR-08 (scale), NFR-09 (ACID integrity).
- **Responsive web** → NFR-02 (3G), NFR-07 (mobile), FR-11.
- **SMS / MoMo** → FR-04, FR-38, FR-39.
- **HTTPS/nginx** → NFR-03, NFR-01 (availability).