**Course:** Interactive Web Development  
**Institution:** University of Rwanda - College of Science and Technology, School of ICT  
**Year of Study:** Year 2 - Computer Engineering  
**Group Members:**

- Registration Number: 225029152
- Registration Number: 225031794

**Supervisor / Teacher:** Dr. Eric Hitimana  
**Date:** 18 September 2026

# Uruhushya Academy

## Development Plan & Timeline

---

## 1. Introduction

This document presents the development plan for **Uruhushya Academy**:
the development methodology, the phases, the planned timeline, the roles
of the two team members, and the milestones with their deliverables.

---

## 2. Development Methodology

The team uses an **iterative, agile-inspired approach** tailored to an
academic assignment:

- Each phase ends with a **working, inspectable result** (a deliverable).
- The two members work on separate modules in parallel where possible.
- Every module is tested as it is built.
- The documentation documents are produced **together with** the code, not
  after it, so the submission is consistent.

---

## 3. Phases and Timeline

The plan below assumes a total duration of **8 weeks**. Adjust the dates
to match the real academic calendar.

| Phase | Duration | Activities | Deliverable |
| --- | --- | --- | --- |
| **P0 — Planning** | Week 1 | Requirements review, environment setup, GitHub repository, task board. | Project plan, repository. |
| **P1 — Core setup** | Week 1–2 | Django project and apps, PostgreSQL schema, authentication, roles. | Working skeleton with login/register. |
| **P2 — Content & Assessment** | Week 2–4 | Lessons, question bank, quiz engine, blocking checkpoints, spaced repetition. | Learner can study and pass quizzes. |
| **P3 — Identity & Check-ins** | Week 4–5 | Liveness photo flow, SMS verification, random check-in scheduling. | Verified learner workflow. |
| **P3b — Instructor Qualification** | Week 5 | Instructor profile, document upload (diploma, teaching certificate, ANPAER/RNP registration), approval workflow, expiry alerts. | Only certified (approved) instructors active. |
| **P4 — Certificates** | Week 5–6 | Certificate generation (serial + QR), verification page, school officer dashboard. | Certificates issued and verified. |
| **P5 — Payment & Admin** | Week 6–7 | Mobile Money integration, admin panel, reports, audit log. | Full administrative workflow. |
| **P6 — Testing & Polish** | Week 7–8 | Security review, load/3G performance check, bug fixes, UX polish. | Tested, deployable system. |
| **P7 — Submission** | Week 8 | Finalise documentation, user manual, demo video, presentation. | Final submission package. |

---

## 4. Team Work Distribution

Two members split modules to reduce conflict and enable parallel work:

### Member 1 — Backend & Data
- Django project setup, models, database.
- Authentication and role management.
- Quiz engine and spaced repetition logic.
- Certificate generation and verification API.
- Instructor qualification records and approval workflow (FR-43…FR-49).

### Member 2 — Frontend & Integrations
- Interface templates (registration, lessons, quizzes, dashboard).
- SMS verification integration.
- Mobile Money payment integration.
- Verification page and certificate download view.

**Jointly:** requirements review, testing, documentation, and the demo.

> Swap duties in a middle week (e.g. Member 2 reviews backend code,
> Member 1 reviews UI) so both understand the whole system for the
> oral defence.

---

## 5. Effort Estimate

| Task group | Estimated effort (person-days) |
| --- | --- |
| Planning and environment | 2 |
| Models and authentication | 5 |
| Lessons and question bank | 6 |
| Quiz and spaced repetition | 7 |
| Identity, SMS, check-ins, instructor qualifications | 7 |
| Certificates and verification | 5 |
| Payment and admin | 4 |
| Testing and security review | 5 |
| Documentation | 6 |
| Demo and presentation | 2 |
| **Total** | **≈ 49 person-days** |

Two members working 3–4 days/week produce ~6–8 person-days/week, fitting
roughly 7–8 weeks.

---

## 6. Milestones

| Milestone | Week | Exit criteria |
| --- | --- | --- |
| M1 — Skeleton runs | 2 | Register/login works; admin can create lessons. |
| M2 — Learning loop works | 4 | Learner completes lesson → quiz → next lesson (blocking checkpoint). |
| M3 — Verification works | 5 | SMS proved, liveness recorded, random check-in scheduled and recorded. |
| M3b — Instructor certification works | 5 | Instructor uploads documents; officer approves; only certified instructor can check-in / be named on certificate. |
| M4 — Certificate works | 6 | Serial + QR certificate issued and verified on public page. |
| M5 — Full workflow | 7 | Learner enrols, pays, studies, passes quiz, gets verified, receives certificate; officer verifies. |
| M6 — Final | 8 | All documentation delivered; demo prepared. |

---

## 7. Testing Strategy

| Level | What is tested |
| --- | --- |
| Unit tests | Model logic, quiz scoring, spaced repetition, serial generation, instructor approval logic. |
| API tests | Each endpoint (auth, lessons, quizzes, certificates). |
| Integration | SMS simulation, payment sandbox, certificate to verification page. |
| UI/UX | Phone-size screens, 3G speed, basic accessibility. |
| Security | Login brute-force protection, file upload validation, role access checks. |

Tools: Django test framework / pytest, manual test checklist, and a
test-data script (500 questions, sample learners).

---

## 8. Risks to the Plan

| Risk | Mitigation |
| --- | --- |
| Scope creep in documentation | Keep P2–P4 locked to the specified requirements; C-requirements only if time allows. |
| SMS/API account delays | Start SMS/payment account requests in Week 1; use sandboxes meanwhile. |
| One member unavailable (exams) | Shared ownership; regular merge of work to GitHub; backup member across duties. |
| Slow mobile performance | Test early on real 3G; optimise images and page weight from P1. |
| Teacher feedback late | Submit documentation mid-way for review at M2 and M4, not only at the end. |

---

## 9. Documentation Schedule

| Document | Owner | Ready by |
| --- | --- | --- |
| 01 Project Description | Joint | Week 1 |
| 02 Requirements Specification | Joint | Week 2 |
| 03 Use Case Diagrams & Descriptions | Member 1 | Week 2 |
| 04 System Design | Member 2 | Week 3 |
| 05 Technology Stack Justification | Member 1 | Week 3 |
| 06 Development Plan (this document) | Joint | Week 4 |
| 07 Risk Analysis & Accreditation Strategy | Member 2 | Week 4 |
| 08 Glossary & References | Joint | Week 6 |

---

## 10. Definition of Done

A task is "done" when:

- The code is merged to GitHub with a clear commit message.
- Unit/API tests for it pass.
- It is demonstrated working in the running system.
- The related part of the documentation is updated.