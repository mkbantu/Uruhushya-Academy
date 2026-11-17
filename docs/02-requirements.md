**Course:** Interactive Web Development  
**Institution:** University of Rwanda - College of Science and Technology, School of ICT  
**Year of Study:** Year 2 - Computer Engineering  
**Group Members:**

- Registration Number: 225029152
- Registration Number: 225031794

**Supervisor / Teacher:** Dr. Eric Hitimana  
**Date:** 18 September 2026

# Uruhushya Academy

## Requirements Specification

---

## 1. Introduction

This document defines the complete set of requirements for the
**Uruhushya Academy** platform. It describes what the system must do
(functional requirements) and how it must behave (non-functional
requirements). Each requirement has a unique identifier so it can be
traced through design, implementation and testing.

Requirements are marked with a priority:

- **M (Must)** — essential; the system is not acceptable without it.
- **S (Should)** — important but workarounds exist.
- **C (Could)** — desirable if time and budget allow.

---

## 2. Actors of the System

| Actor | Description |
| --- | --- |
| **Learner** | A person over 18 who registers to study road law. |
| **Instructor** | A certified road-law trainer who prepares content and performs verification check-ins. |
| **School Officer** | Staff of the ANPAER-accredited partner school who issue certificates. |
| **RNP Officer** | National Police examiner who verifies a certificate before the theory test. |
| **Administrator** | Platform manager who administers users, roles and settings. |
| **Visitor** | Unregistered person who views public information only. |

---

## 3. Functional Requirements

### 3.1 Registration and Identity (Module 1)

| ID | Requirement | Priority |
| --- | --- | --- |
| FR-01 | The system shall allow a visitor to create a learner account using their national ID number. | M |
| FR-02 | The system shall validate the national ID number format and uniqueness. | M |
| FR-03 | The system shall capture a photo of the learner (liveness check) during registration. | M |
| FR-04 | The system shall require the learner to verify their phone number by SMS code. | M |
| FR-05 | The system shall allow a learner to log in with phone number and password. | M |
| FR-06 | The system shall support password recovery via SMS or email. | M |
| FR-07 | The system shall prevent registration by a person already active on the platform. | S |

### 3.2 Lessons (Module 2)

| ID | Requirement | Priority |
| --- | --- | --- |
| FR-08 | The system shall display lessons organised by topic (traffic signs, rules, signals, penalties). | M |
| FR-09 | The system shall present lessons in the three RNP test languages: Kinyarwanda, English, French. | M |
| FR-10 | The system shall only unlock Lesson N+1 after Lesson N is completed. | M |
| FR-11 | Lessons shall be viewable on phone, tablet and desktop browsers. | M |
| FR-12 | The system shall record the learner's progress through every lesson. | M |

### 3.3 Assessment and Spaced Repetition (Modules 3–4)

| ID | Requirement | Priority |
| --- | --- | --- |
| FR-13 | The system shall provide a randomized quiz after each lesson. | M |
| FR-14 | A quiz question bank of at least 500 questions shall exist. | M |
| FR-15 | The system shall require a passing score (e.g. 60%) to unlock the next lesson. | M |
| FR-16 | The system shall allow a learner to retake a failed quiz after a defined delay. | M |
| FR-17 | The system shall re-ask correctly answered questions after a growing gap (spaced repetition). | M |
| FR-18 | The system shall track and display the learner's accuracy per topic. | S |
| FR-19 | The system shall prevent an exam paper from being identical on consecutive attempts. | M |

### 3.4 Verification Check-ins (Module 5)

| ID | Requirement | Priority |
| --- | --- | --- |
| FR-20 | The system shall schedule random verification check-ins during a learner's course. | M |
| FR-21 | A check-in shall require the learner to confirm identity via a photo prompt and/or an instructor call. | M |
| FR-22 | The system shall record the result of every check-in (passed / failed / missed). | M |
| FR-23 | The system shall warn the learner if a check-in is missed or failed. | S |
| FR-24 | Repeated failed check-ins shall suspend the learner's course pending review. | S |

### 3.5 Certificate and Verification (Module 6)

| ID | Requirement | Priority |
| --- | --- | --- |
| FR-25 | On course completion, the School Officer shall be able to issue a certificate. | M |
| FR-26 | Each certificate shall have a unique serial number. | M |
| FR-27 | The certificate shall show the learner's name, ID number, course, dates and serial number. | M |
| FR-28 | The certificate PDF shall include a scanning QR code linking to its verification page. | M |
| FR-29 | A verification page shall allow anyone to check a serial number and see if the certificate is valid. | M |
| FR-30 | The verification page shall not reveal sensitive data (e.g. full phone number). | M |
| FR-31 | The system shall prevent a certificate from being issued to a learner who failed check-ins. | M |

### 3.6 Roles and Administration

| ID | Requirement | Priority |
| --- | --- | --- |
| FR-32 | The system shall provide separate dashboards for Learner, Instructor, School Officer, RNP Officer and Administrator. | M |
| FR-33 | The Administrator shall be able to create, deactivate and manage user accounts. | M |
| FR-34 | The School Officer shall be able to view, approve and issue certificates. | M |
| FR-35 | The RNP Officer shall have read-only access to certificate verification. | M |
| FR-36 | The system shall keep an audit log of all administrative actions. | S |
| FR-37 | The system shall allow staff to export learner reports (e.g. CSV). | C |

### 3.7 Payment (optional for V1)

| ID | Requirement | Priority |
| --- | --- | --- |
| FR-38 | The system shall allow a learner to pay for course access (MTN MoMo / Airtel Money / card). | S |
| FR-39 | The system shall record payment status and issue receipts from Irembo-compatible billing numbers where applicable. | C |

### 3.8 Public Pages

| ID | Requirement | Priority |
| --- | --- | --- |
| FR-40 | The system shall display a public homepage describing the course and its legitimacy. | M |
| FR-41 | The system shall display the partner school's ANPAER accreditation number. | M |
| FR-42 | The system shall display the course price and steps to obtain the RNP theory test. | S |

### 3.9 Instructor Qualification (Regulatory Compliance)

The September 2026 reform tied the certificate's validity to the person who
teaches the lessons. The platform enforces the same rule as the physical
classroom:

| ID | Requirement | Priority |
| --- | --- | --- |
| FR-43 | The system shall store, for every instructor, proof of minimum qualification: secondary school certificate, diploma, and teaching certificate. | M |
| FR-44 | The system shall record the instructor's road-law specialisation and ANPAER/RNP registration number. | M |
| FR-45 | An instructor shall only be marked "certified and active" when all required qualification documents are uploaded, valid and approved. | M |
| FR-46 | Only certified and active instructors shall be able to perform verification check-ins or authorise a certificate. | M |
| FR-47 | The system shall record which instructor delivered each learner's course and print that instructor's name on the certificate. | M |
| FR-48 | The system shall alert the School Officer when an instructor's qualification document is expiring or missing. | S |
| FR-49 | The Administrator shall be able to view, approve and reject instructor qualification documents. | M |

> **Rationale.** The reform did not ban online teaching; it banned
> *uncertified* teaching. By requiring certified road-law instructors (the
> same qualification as a classroom teacher), the platform satisfies the
> reform while changing only the delivery room.

---

## 4. Non-Functional Requirements

| ID | Requirement | Priority |
| --- | --- | --- |
| NFR-01 | **Availability:** the system shall be operational at least 99% of the time during business hours. | M |
| NFR-02 | **Performance:** pages shall load in under 3 seconds on a 3G connection. | M |
| NFR-03 | **Security:** passwords shall be stored hashed; all sensitive data encrypted in transit (HTTPS). | M |
| NFR-04 | **Security:** identity data shall be stored and shared in line with Rwanda's data protection law (Law No. 058/2021). | M |
| NFR-05 | **Privacy:** learner data shall not be visible to other learners. | M |
| NFR-06 | **Usability:** the interface shall be simple enough for a user with a basic smartphone. | M |
| NFR-07 | **Compatibility:** the system shall work on Android 5+ and iOS 11+ mobile browsers. | S |
| NFR-08 | **Scalability:** the system shall support at least 5,000 concurrent learners. | S |
| NFR-09 | **Integrity:** quiz results and certificates shall be tamper-evident (verified by serial + signature). | M |
| NFR-10 | **Auditability:** all check-in and certificate events shall be logged with timestamps. | M |
| NFR-11 | **Maintainability:** code shall be modular with clear separation of frontend and backend. | S |
| NFR-12 | **Accessibility:** basic contrast and font-size support for visually impaired users. | C |

---

## 5. Data Requirements Summary

The system stores data about:

- **Learners** (name, ID number, phone, password hash, photo, language).
- **Instructors** (name, ID, diplomas, teaching certificate, road-law specialisation, ANPAER/RNP registration number, qualification document files, approval status).
- **Lessons** (title, topic, content, language, order).
- **Questions and answers** (text, options, correct answers, topic, difficulty).
- **Attempts** (learner, quiz, answers, score, timestamp).
- **Check-ins** (learner, type, status, timestamp).
- **Certificates** (serial number, learner, issue date, expiry, status).
- **Payments** (learner, amount, method, reference, status).
- **Audit log** (actor, action, target, timestamp).

---

## 6. Constraints and Assumptions

- The platform does **not** replace the RNP theory test; the theory test remains managed by RNP at accredited centres.
- The certificate is issued by the *partner school* (ANPAER-accredited), not by the platform itself.
- All content and check-ins are delivered by **certified road-law instructors** (secondary + diploma + teaching certificate) employed by the partner school — the same standard as the physical classroom.
- Course content must follow the approved national road-law syllabus used by RNP.
- The first version assumes the partner school already holds a valid ANPAER licence.

---

## 7. Acceptance Criteria (Summary)

The system will be considered accepted when:

1. A learner can register with ID + liveness check and complete the course from a phone.
2. Lessons, quizzes, and spaced-repetition blocking checkpoint behaviour all work as specified.
3. A certificate can be issued with a unique serial and verified on the public page.
4. All M-priority functional and non-functional requirements pass their tests.

---

## 8. Requirements Traceability

Every FR/NFR will be mapped in the test plan to:

- its use case (Document 3),
- its design component (Document 4),
- its test case (test plan produced during implementation).

This guarantees that nothing described here is lost during development.