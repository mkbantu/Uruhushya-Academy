# Uruhushya Academy

## Project Technical Report — Web Technology

**UNIVERSITY OF RWANDA**  
**COLLEGE OF SCIENCE AND TECHNOLOGY — SCHOOL OF ICT**  
**COMPUTER AND SOFTWARE ENGINEERING DEPARTMENT**  
**NYARUGENGE CAMPUS**

**MODULE CODE/TITLE:** INTERACTIVE WEB DEVELOPMENT

**Project Technical Report — Web Technology Technical Assessment 2026**

**URUHUSHYYA ACADEMY: ONLINE ROAD-LAW TRAINING AND CERTIFICATION SYSTEM**  
*Case of [Partner Driving School], Kigali, Rwanda*

**Group Members:**

- Student Number: 225029152
- Student Number: 225031794

**Year of study:** Year 2 — Computer Engineering  
**Date:** 18 September 2026

---

## Table of Contents

- Table of Contents (automatic)
- Table of Figures (automatic)
- List of Abbreviations
- Chapter 1. Introduction
  - 1.1 Historical background of the case study
  - 1.2 Problem statement
  - 1.3 Objectives of the project
  - 1.4 Expected Outcomes
  - 1.5 Project Rationale (Importance to the community)
- Chapter 2. System Analysis and Design
  - 2.1 System Analysis
    - 2.1.1 Intended users of the project
    - 2.1.2 Intended system partners
  - 2.2 System Design
    - 2.2.1 High-Level Architecture
    - 2.2.2 UI design (sketch of the UI module) and Flowcharts
    - 2.2.3 Database design with ERD and relationships
- Chapter 3. Implementation
  - 3.1 Introduction of the section
  - 3.2 Screenshots with captions and discussion
- Chapter 4. Conclusion and Recommendation
- Appendix
  - GitHub repository link and credentials

---

## Table of Figures

| Figure | Caption |
| --- | --- |
| Figure 1 | High-Level System Architecture of Uruhushya Academy |
| Figure 2 | Use Case Diagram of Uruhushya Academy |
| Figure 3 | Learner Registration (Identity Verification) Flowchart |
| Figure 4 | Lesson-to-Quiz (Blocking Checkpoint) Flowchart |
| Figure 5 | Certificate Issuance and Verification Flowchart |
| Figure 6 | Entity-Relationship Diagram of Uruhushya Academy |
| Figure 7 | UI wireframe — Landing page |
| Figure 8 | UI wireframe — Learner dashboard |
| Figure 9 | UI wireframe — Lesson page |
| Figure 10 | UI wireframe — Certificate verification page |
| Figure 11 | Screenshot — Registration page |
| Figure 12 | Screenshot — Login page |
| Figure 13 | Screenshot — Learner dashboard |
| Figure 14 | Screenshot — Lesson page |
| Figure 15 | Screenshot — Quiz page |
| Figure 16 | Screenshot — Certificate page |
| Figure 17 | Screenshot — Certificate verification page |
| Figure 18 | Screenshot — School officer dashboard (certificate management) |

---

## List of Abbreviations

| Abbreviation | Full form |
| --- | --- |
| ANPAER | Association Nationale des Professionnels d'Auto-Écoles au Rwanda |
| API | Application Programming Interface |
| CRUD | Create, Read, Update, Delete |
| CSS | Cascading Style Sheets |
| DB | Database |
| ERD | Entity-Relationship Diagram |
| HTML | Hypertext Markup Language |
| HTTP(S) | Hypertext Transfer Protocol (Secure) |
| ICT | Information and Communication Technology |
| ID | Identification |
| JWT | JSON Web Token |
| PDL | Provisional Driving Licence |
| QR | Quick Response (code) |
| RDB | Rwanda Development Board |
| RNP | Rwanda National Police |
| SQL | Structured Query Language |
| UML | Unified Modeling Language |
| USSD | Unstructured Supplementary Service Data |
| UI/UX | User Interface / User Experience |

---

## Chapter 1. Introduction

### 1.1 Historical background of the case study

Getting a driving licence in Rwanda is a two-stage process administered by
the **Rwanda National Police (RNP)**. A candidate first passes a **theory
test** on road law (the road code) to obtain a **Provisional Driving
Licence (PDL)**, then a practical test to obtain the **definitive driving
licence**. Applications and payments are handled on the national
e-government platform, **Irembo** (www.irembo.gov.rw), also accessible via
USSD `*909#`.

In 2026, the RNP, working with the association of driving schools
(**ANPAER**), introduced major reforms to the training and examination
system. From **September 2026**, every candidate must present, on exam day,
a **certificate or proof from a driving school** confirming that they
completed the required road-law training before being allowed to sit the
theory test. The reforms also require road-law lessons to follow an
approved curriculum with a respected minimum duration, and to be taught by
certified instructors. Because these reforms were written around the
physical classroom, they require the *teacher* — not the room: instructors
must hold minimum secondary education, a diploma and a teaching
certificate, and specialise in road law; training must run under an
ANPAER-licensed school over the official minimum duration. This project
keeps those exact requirements and only moves the delivery online.

The case study of this project is a **partner driving school** accredited
by ANPAER, which delivers road-law training but currently has **no online
channel**. The school loses learners who cannot attend fixed classroom
sessions, and it lacks a digital, verifiable record of training. This
project, **Uruhushya Academy**, is the online platform that serves such a school.

### 1.2 Problem statement

The reforms above solved one problem but created another:

1. **Certificates can be faked.** Before the reform, there was no reliable
   way to prove a person studied road law. Requiring a school certificate
   improves this, but a paper certificate is still easy to forge or buy.

2. **Working people cannot attend the classroom.** The certificate is tied
   to physical classroom attendance of a fixed duration (often about three
   months). People who work long or irregular hours — truck drivers,
   nurses, security guards, market traders — cannot attend these sessions.
   They are therefore forced either to abandon getting a licence or to buy a
   fraudulent certificate, which defeats the whole purpose of the reform.

The root cause is that the current system equates **attendance** with
**learning**. A person may sit in class for three months and learn nothing;
another may study alone consistently and learn everything. There is no
system that recognises verifiable self-study.

### 1.3 Objectives of the project

**Overall objective:** To design and develop a web-based platform that
delivers the approved road-law training online, verifies that learning
genuinely took place, and issues a certificate that the RNP accepts on
theory-test day.

**Specific objectives:**

1. To analyse the RNP/ANPAER road-law training and certification
   requirements.
2. To design an online, self-paced learning model whose completion cannot
   reasonably be faked.
3. To develop a responsive web application implementing the model
   (registration, lessons, quizzes, spaced repetition, check-ins, and
   certificate generation).
4. To make the certificate verifiable online through a unique serial number
   and QR code.
5. To test the system and evaluate it with real learners.

### 1.4 Expected Outcomes

- A responsive web application reachable from a phone, tablet or computer.
- A learner able to complete the road-law course at any hour and obtain an
  **already-verified training certificate**.
- A **public verification page** where an RNP officer can confirm a
  certificate in seconds.
- A dashboard for the partner school to monitor learners and issue
  certificates.
- A reduction in fraudulent certificates and an increase in access to
  training for working people.

### 1.5 Project Rationale (Importance to the community)

- **Access:** gives 24/7 workers and rural learners a legal path to the
  required training without losing work time.
- **Road safety:** ensures more licence holders actually understand road
  law, which reduces accidents.
- **Integrity:** replaces forgeable paper with an online-verifiable
  certificate, helping the RNP and ANPAER fight fraud.
- **Economic:** learners and schools spend less; training scales beyond the
  walls of a classroom.
- **National alignment:** supports Rwanda's digital-government agenda
  (Irembo) and the road-safety goals of the RNP.

---

## Chapter 2. System Analysis and Design

### 2.1 System Analysis

The current process requires learners to physically attend classroom road-law
lessons for a fixed period, after which the school writes a paper
certificate. The proposed system keeps the official curriculum and the
official certificate, but moves the *learning* online and attaches verifiable
evidence (identity checks, quiz records, check-ins) to that learning.

**Processes needed:** registration and identity verification, content
delivery, assessment, spaced repetition, verification check-ins, certificate
issuance, certificate verification, and administration.

#### 2.1.1 Intended users of the project

| User | Role |
| --- | --- |
| **Learner** | A person aged 18+ studying road law online. |
| **Instructor** | Certified road-law trainer (secondary + diploma + teaching certificate, road-law specialisation); manages content and performs live check-ins; named on certificates. |
| **School Officer** | Staff of the accredited partner school; approves instructor qualifications; issues/revokes certificates. |
| **RNP Officer** | Verifies a certificate before allowing the theory test. |
| **Administrator** | Manages users, roles, and system settings. |

#### 2.1.2 Intended system partners

| Partner | Contribution |
| --- | --- |
| **ANPAER-accredited driving school** | Issues the certificate under its licence; supplies official curriculum. |
| **Rwanda National Police (RNP)** | Recognises the certificate; the destination of the learner (theory test). |
| **ANPAER** | Regulatory association for driving schools. |
| **SMS gateway provider** | Sends OTP and notification messages. |
| **Mobile Money operators (MTN/Airtel)** | Collect course fees. |
| **Irembo** | The learner's next step (theory-test registration and payment) — integration/instruction point. |

### 2.2 System Design

Uruhushya Academy is designed as a **three-tier web application**:

- **Presentation tier** — responsive HTML/CSS/JavaScript pages.
- **Application tier** — Python (Django) business logic and REST API.
- **Data tier** — PostgreSQL database and media storage.

#### 2.2.1 High-Level Architecture

**Figure 1 — High-Level System Architecture of Uruhushya Academy**

```
+---------------------------------------------------+
|        PRESENTATION TIER (Browser)                |
|  Learner pages | Staff dashboard | Verify page    |
+---------------------------------------------------+
                        | HTTPS / JSON
+---------------------------------------------------+
|        APPLICATION TIER (Django / DRF)            |
|  Auth & Identity | Lessons | Quizzes | Spaced     |
|  Repetition | Check-ins | Certificates | Payments |
+---------------------------------------------------+
      |               |                |         |
+-----------+  +--------------+  +---------+  +--------+
| PostgreSQL|  | Media storage|  | SMS API |  | MoMo   |
| (data)    |  | (photos, PDF)|  |         |  | API    |
+-----------+  +--------------+  +---------+  +--------+
```

**Figure 2 — Use Case Diagram of Uruhushya Academy**

```
                 +-------------------------------------+
                 |      Uruhushya Academy Online Road-Law        |
                 |      Training System                |
                 +-------------------------------------+
  Learner ---> Register, Study lessons, Take quiz,
               Spaced repetition, Answer check-in,
               Download certificate
  Instructor -> Manage question bank, Perform check-ins
  School Officer -> Issue certificate, Revoke certificate
  RNP Officer -> Verify certificate (read-only)
  Administrator -> Manage accounts and settings
```

#### 2.2.2 UI design (sketch of the UI module) and Flowcharts

**Figure 3 — Learner Registration (Identity Verification) Flowchart**

```
Start
  |
Enter national ID + name + phone
  |
Validate ID (format & uniqueness) --(invalid)--> Show error --> back
  | (valid)
Capture live photo (liveness check)
  |
Send SMS OTP ---- OTP correct? --(no)--> Resend OTP --> back
  | (yes)
Set password
  |
Create verified account
  |
End
```

**Figure 4 — Lesson-to-Quiz (Blocking Checkpoint) Flowchart**

```
Start lesson --> Read content --> Mark complete
   |
Generate randomized quiz
   |
Learner answers --> Score
   |
Score >= 60%? --(no)--> Show feedback --> wait delay --> Retake
   | (yes)
Unlock next lesson
   |
Queue answered questions for spaced repetition
   |
End
```

**Figure 5 — Certificate Issuance and Verification Flowchart**

```
Course complete & all check-ins passed?
   | (yes)
School Officer confirms learner identity
   |
Generate unique serial + QR code
   |
Create certificate PDF --> store
   |
Learner downloads certificate
   |
RNP Officer scans QR / enters serial on verify page
   |
Valid / Revoked / Not found  --> End
```

**UI wireframes (sketch):**

- **Figure 7 — Landing page:** header with logo "Uruhushya Academy"; hero text; three
  steps (Learn -> Practice -> Get certified); the partner school's ANPAER
  licence number; "Start learning" button; "Verify a certificate" link.
- **Figure 8 — Learner dashboard:** progress bar; current lesson card; next
  quiz; schedule of check-ins; certificate status.
- **Figure 9 — Lesson page:** lesson title; text and signs images; previous/
  next navigation; "Take quiz" button (locked until lesson read).
- **Figure 10 — Verification page:** input box for serial number; result
  panel (green VALID / red REVOKED / grey NOT FOUND); QR scan hint.

#### 2.2.3 Database design with ERD and relationships

**Figure 6 — Entity-Relationship Diagram of Uruhushya Academy**

Core entities and relationships:

```
USER 1---1 LEARNER_PROFILE
USER 1---1 INSTRUCTOR_PROFILE
INSTRUCTOR_PROFILE 1---N CHECK_IN   (certified instructor performs check-ins)
INSTRUCTOR_PROFILE 1---N CERTIFICATE (certificate names its instructor)
LEARNER_PROFILE 1---N ENROLLMENT
COURSE 1---N ENROLLMENT
COURSE 1---N LESSON
LESSON 1---N QUESTION
ENROLLMENT 1---N QUIZ_ATTEMPT
LEARNER_PROFILE 1---N CHECK_IN
ENROLLMENT 1---N CHECK_IN
ENROLLMENT 1---0..1 CERTIFICATE
LEARNER_PROFILE 1---N PAYMENT
USER 1---N AUDIT_LOG
```

**Entity attributes (summary):**

| Entity | Key attributes |
| --- | --- |
| **USER** | id (PK), phone, email, password_hash, role, created_at |
| **LEARNER_PROFILE** | id (PK), user_id (FK), national_id, name, photo, liveness_ok, language |
| **INSTRUCTOR_PROFILE** | id (PK), user_id (FK, unique), name, diploma_cert, teaching_cert, specialisation (road_law/technical), anpaer_reg_no, approved, approved_by, approved_at, expires_on |
| **COURSE** | id (PK), name, syllabus_version, price |
| **ENROLLMENT** | id (PK), learner_profile_id (FK), course_id (FK), start_date, finish_date, progress, status |
| **LESSON** | id (PK), course_id (FK), title, topic, language, order, content |
| **QUESTION** | id (PK), lesson_id (FK), text, options, correct_answer, difficulty, topic |
| **QUIZ_ATTEMPT** | id (PK), enrollment_id (FK), learner_profile_id (FK), lesson_id (FK), score, passed, attempted_at |
| **CHECK_IN** | id (PK), enrollment_id (FK), learner_profile_id (FK), instructor_id (FK, nullable), type, status, scheduled_at, responded_at |
| **CERTIFICATE** | id (PK), enrollment_id (FK, unique), instructor_id (FK), serial (unique), issued_on, status, qr_code |
| **PAYMENT** | id (PK), learner_profile_id (FK), amount, method, reference, status, paid_at |
| **AUDIT_LOG** | id (PK), user_id (FK), action, target, timestamp |

**Relationships in words:**

- One user has exactly one learner profile (for learners) or one instructor
  profile (for instructors).
- Every check-in is linked to the certified instructor who performed it
  (when live), so RNP can trace each verification to a qualified teacher.
- A learner profile has one enrolment per course.
- A course contains many lessons; a lesson has many questions.
- An enrolment produces many quiz attempts and many check-ins.
- A completed enrolment earns at most one certificate; the certificate names
  the enrolled learner and the instructor assigned to their course.
- Certificates and admin actions are recorded in the audit log.

---

## Chapter 3. Implementation

### 3.1 Introduction of the section

This chapter presents the implemented system through screenshots with
captions and a discussion of each page. The platform was implemented with
the structure described in Chapter 2. *(During implementation, replace the
placeholders below with actual screenshots and complete the discussion of
each screen.)*

### 3.2 Screenshots with captions and discussion

**Figure 11 — Registration page**  
*Caption:* Learner registration with national ID, phone and liveness photo.  
*Discussion:* This page is the entry point. The learner enters their
national ID and phone number; the system validates the ID format and
uniqueness, requests a live photo to confirm presence (liveness), and sends
an SMS one-time password. This screen is what makes the whole system
trustworthy, because it binds the training record to a real, present person.
*(~one page of discussion)*

**Figure 12 — Login page**  
*Caption:* Learner/School Officer login with phone number and password.  
*Discussion:* Authenticates users and routes them to the correct dashboard
by role (learner, instructor, school officer, administrator). Passwords are
hashed; sessions use secure tokens. *(~one page)*

**Figure 13 — Learner dashboard**  
*Caption:* Learner progress dashboard.  
*Discussion:* Shows the progress bar, the current lesson, the next quiz, the
schedule of verification check-ins, and certificate status. It gives the
learner clarity on what to do next, at any hour. *(~one page)*

**Figure 14 — Lesson page**  
*Caption:* Road-law lesson with signs and rules.  
*Discussion:* Presents approved curriculum content in the learner's chosen
language (Kinyarwanda, English, French). The "Take quiz" button is locked
until the lesson is completed, enforcing the blocking-checkpoint model.
*(~one page)*

**Figure 15 — Quiz page**  
*Caption:* Randomized lesson quiz with instant scoring.  
*Discussion:* Generates a randomized quiz from the question bank, scores it,
and unlocks the next lesson at 60% or above. Correctly answered questions are
queued for spaced repetition so knowledge is tested again days later.
*(~one page)*

**Figure 16 — Certificate page**  
*Caption:* Generated certificate with serial number, QR code, and the names
of the certified instructor and partner school.  
*Discussion:* Issued by the school officer only after all check-ins pass and
only when the assigned instructor is certified (secondary + diploma +
teaching certificate, road-law specialisation). Contains the learner name,
ID, course, dates, the partner school's ANPAER licence number, the certified
instructor's name, a unique serial, and a QR linking to the verification
page — so RNP sees not just a paper, but who taught, where, and that it is
verifiable. *(~one page)*

**Figure 17 — Certificate verification page**  
*Caption:* Public verification result for RNP officers.  
*Discussion:* Anyone (especially the RNP officer at the test centre) can
enter a serial or scan the QR to see VALID / REVOKED / NOT FOUND. This turns
a paper certificate into a live, checkable record. *(~one page)*

**Figure 18 — School officer dashboard**  
*Caption:* Certificate management and learner monitoring.  
*Discussion:* Lists learners, completion status and check-in results, and
provides the issue/revoke actions with an audit trail. *(~one page)*

---

## Chapter 4. Conclusion and Recommendation

**State of the implemented system.** The Uruhushya Academy platform achieves the core
objectives: online registration with identity verification, self-paced
lessons, blocking-checkpoint quizzes, spaced repetition, verification
check-ins, verifiable certificates, and certified-instructor compliance
(qualification records so only certified road-law instructors teach and are
named on certificates). At the time of reporting, the
system meets approximately **[___]%** of the objectives. *(Insert the actual
percentage and explain what is complete and what remains — for example, if
payments and SMS live integration are not yet deployed, state this
honestly.)*

**Recommendations:**

- **To the lecturer (technicalities):** recommend continuing the project
  toward full integration with the RNP/Irembo workflow, and adding automated
  tests for the certificate and verification modules.
- **To the school (time constraints):** recommend a phased rollout and a
  small pilot group so feedback is gathered before scaling, given limited
  time and resources.
- **To the partners (school owners):** recommend adopting the platform as
  the official online channel, keeping the ANPAER licence and curriculum
  data up to date, and training staff on the officer dashboard.
- **To the users (learners):** recommend basic digital-literacy guidance and
  a help line, so workers new to online learning can complete the course
  confidently.
- **To the beneficiaries (learners/customers):** recommend that they verify
  their own certificate after issuance and keep their serial number safe for
  the RNP theory-test day.

---

## Appendix

- **GitHub repository (deployed project):** [repository URL]
- **Account/username:** [demo account]
- **Password:** [demo password]

> Note: replace the placeholders in this report with the real repository
> link and demo credentials before submission.