**Course:** Interactive Web Development  
**Institution:** University of Rwanda - College of Science and Technology, School of ICT  
**Year of Study:** Year 2 - Computer Engineering  
**Group Members:**

- Registration Number: 225029152
- Registration Number: 225031794

**Supervisor / Teacher:** Dr. Eric Hitimana  
**Date:** 18 September 2026

# Uruhushya Academy

## Risk Analysis & Accreditation Strategy

---

## 1. Introduction

This document analyses the risks of the **Uruhushya Academy** project —
technical, legal, financial and organisational — and defines the strategy
for making the platform's certificate legitimate under the Rwandan legal
framework (ANPAER and Rwanda National Police rules).

---

## 2. Legal and Regulatory Context

Under the reforms introduced by the Rwanda National Police in September
2026:

1. Every candidate must present, on exam day, **a certificate or proof from
   the driving school they attended**, confirming completion of the
   required training, before sitting the official theory test.
2. **Driving schools** must be licensed and are monitored by **ANPAER**
   (Rwanda Association for auto driving schools) together with the RNP.
3. Instructors must be certified (secondary school + diploma + teaching
   certificate) and specialise in either technical driving or road law.
4. Road-law lessons follow a nationally approved curriculum with a
   respected minimum duration.
5. Exams at RNP centres are increasingly automated (tablet-based).

**Consequence:** a certificate's validity does **not** come from the
document itself but from the *issuing school's licence*. The platform must
therefore attach itself to the legal chain.

### 2.1 The "Physical Classroom" Requirement and How the Platform Satisfies It

The reform was written around the **physical classroom**: it assumes a
learner attends lessons in person, taught by certified instructors, over a
minimum duration. An online platform must prove it preserves every element
the reform was protecting:

| Reform element | Physical classroom | Uruhushya Academy equivalent |
| --- | --- | --- |
| **Certified teachers** | Certified road-law instructors teach in person. | The *same* certified instructors (secondary + diploma + teaching certificate, road-law specialisation) prepare, review and deliver the online content, and perform live check-ins. |
| **School licence** | Training happens under an ANPAER-licensed school. | The platform delivers under the partner school's licence; the school issues certificates. |
| **Minimum duration** | A learner must study over the official minimum period. | The course is paced over the same official minimum duration (calendar-based, not faster), enforced by the platform. |
| **Verified attendance** | Physical presence is observed by the teacher. | Identity-verified enrolment, liveness checks, and random live check-ins prove the *same person* did the training. |
| **Traceable records** | Paper registers. | Digital audit trail (learner, instructor, quizzes, check-ins, serials) the school can show ANPAER/RNP. |

**Key point:** the reform does **not** require a building — it requires
certified instructors, a licensed school, a genuine minimum duration and
proof the learner actually studied. The platform replaces the *room*, not
the *requirements*.

### 2.2 Instructor Qualification Requirements (RNP/ANPAER)

For every instructor on the platform, the following must hold — identical
to the physical classroom:

1. **Minimum education:** secondary school completion.
2. **Professional diploma:** a relevant diploma (e.g. teaching / road
   transport / driving instruction).
3. **Teaching certificate:** a recognised teaching qualification.
4. **Specialisation:** road law (the lessons offered here), or technical
   driving for the practical side — not mixed.
5. **Employed by the licensed partner school** and registered with
   ANPAER/RNP.
6. **Records kept by the system:** the platform uploads and stores each
   instructor's documents (FR-43), marks them approved or rejected
   (FR-49), blocks non-certified instructors from teaching duties
   (FR-45, FR-46), and prints the instructor's name on every certificate
   (FR-47).

Failing any of these makes a certificate legally weak — see Risk R11 below.

---

## 3. Accreditation Strategy

### 3.1 Recommended Path (V1): Partnership with an ANPAER-Accredited School

```
[Uruhushya Academy (online platform)]
             |  Training service agreement
             v
[ANPAER-accredited partner school]
             |  Issues certificates under its licence
             v
[RNP theory test centre] --> accepts certificate on exam day
```

Steps:

1. Identify 1–2 licensed driving schools in Kigali (or the region) that
   lack an online channel.
2. Sign a service agreement: the platform delivers road-law training and
   verification; the school issues certificates under its licence.
3. Ensure the school's licence number and name appear on every certificate
   and on the verification page.
4. Map the platform's course to the nationally approved syllabus the school
   already uses, keeping the official lesson durations (e.g. 3 months of
   *total* training program with online self-paced study, plus recorded
   attendance for school reporting).
5. Keep audit records that the school can show ANPAER/RNP inspectors:
   learner identity, quiz results, check-in records, certificate serials.

### 3.2 Long-term Path: Becoming a Driving School

- Build the required **physical exam/training grounds** and vehicles to
  modern standards.
- Recruit certified technical instructors (secondary + diploma + teaching
  certificate).
- Apply for a school licence through **ANPAER** procedures.
- Pass RNP supervision visits.
- Then the platform itself can directly issue certificates.

This path is slower (many months) and is therefore Phase 2, not V1.

### 3.3 What the Platform Must Never Do

- Issue certificates in its own name without a licence.
- Call itself "accredited" without ANPAER approval.
- Understate the official course duration to make enrolments faster.
- Bypass the RNP theory test (the platform never "passes" anyone on the
  RNP exam).

---

## 4. Risk Register

Risks are rated by **Likelihood (L)** and **Impact (I)** on a scale of
1 (low) to 5 (high). **Exposure = L × I.**

| # | Risk | L | I | Exposure | Mitigation |
| --- | --- | --- | --- | --- | --- |
| R1 | The partner school loses or fails to renew its ANPAER licence. | 2 | 5 | 10 | Contract states licence validity; platform monitors licences; keep a backup partner school. |
| R2 | RNP changes certificate rules again after this assignment. | 3 | 4 | 12 | Follow RNP/ANPAER announcements; design certificate fields to match official requirements; keep PDF format flexible. |
| R3 | Fraud: a learner gets someone else to do quizzes/check-ins. | 3 | 5 | 15 | Liveness photo at registration; random live check-ins; photo re-verification at issue; audit log. |
| R4 | Fake certificate claims about the platform (impostor website). | 3 | 4 | 12 | Unique serial + QR verification page; HTTPS domain; "verify a certificate" publicly visible. |
| R5 | Payment/SMS API failures (downtime). | 3 | 3 | 9 | Use local reliable gateways; queue and retry; sandbox fallback during development. |
| R6 | Low adoption because workers distrust online training. | 3 | 4 | 12 | Display the partner school licence; provide a help line; free sample lessons; testimonial pilot. |
| R7 | Data protection breach (national IDs, photos). | 2 | 5 | 10 | Encryption, HTTPS, least-privilege roles, audit log, compliance with Law No. 058/2021 on data protection. |
| R8 | Content does not match the actual RNP question syllabus. | 3 | 4 | 12 | Align question bank with the official road code and the partner school materials; review with instructors. |
| R9 | Academic scope creep — system too big for the deadline. | 4 | 3 | 12 | Stay within requirements doc; cut C-requirements if time runs out; clear Milestones. |
| R10 | Team/communication issues (2 members). | 2 | 3 | 6 | Daily short sync; GitHub issues; shared board. |
| R11 | RNP/ANPAER reject certificates because the *teacher* is not certified, or because training looks "online-only" instead of school-based. | 3 | 5 | 15 | Platform enforces certified-instructor rules (FR-43…FR-49); certificates name the certified instructor and partner school; live check-ins by certified staff prove supervised training; keep official minimum duration. |
| R12 | An instructor's teaching certificate / ANPAER registration expires mid-course. | 2 | 4 | 8 | Store expiry dates ("expires_on") and alert School Officer (FR-48); suspend the affected learners only with a certified replacement instructor. |

### 4.1 Highest Risks to Watch (Top 3)

1. **R3 — Identity fraud** (integrity of the whole idea).
2. **R2/R1 — Regulatory change or licence loss** (validity of certificates).
3. **R11 — Certificates rejected because instructors are not certified** (the platform's core legal risk).

---

## 5. Risk Response Plan Summary

| Strategy | Risks covered |
| --- | --- |
| **Avoid** — never issue certificates without a licensed partner. | R1, R2, R11 |
| **Mitigate** — identity liveness, check-ins, audit trail, certified-instructor enforcement. | R3, R4, R11, R12 |
| **Transfer** — service agreements clearly allocate liability to the school for licensing, to payment/SMS providers for uptime. | R1, R5 |
| **Accept** — content syllabus risk managed by continuous review. | R8, R9, R10 |

---

## 6. Compliance Checklist

- [ ] Partner school licence number displayed on public pages and certificates.
- [ ] Every instructor holds secondary + diploma + teaching certificate, road-law specialisation (FR-43…FR-47).
- [ ] Instructor qualification documents and expiry dates stored and monitored (FR-48).
- [ ] Course named to match the official road-law curriculum.
- [ ] Lesson duration policy consistent with ANPAER minimums.
- [ ] Privacy policy published (Law No. 058/2021).
- [ ] Certificate verification page open to RNP officers.
- [ ] Audit trail retained for at least the period required by the school/ANPAER.

---

## 7. Traceability

| Risk response | Related requirement |
| --- | --- |
| Liveness + check-ins | FR-03, FR-20 … FR-24 |
| Serial + QR verification | FR-26, FR-28, FR-29 |
| Role-based access + audit | FR-32, FR-36, NFR-10 |
| Certified-instructor enforcement | FR-43 … FR-49 |
| Data protection | NFR-04, NFR-05 |
| Partner school licence shown | FR-41 |