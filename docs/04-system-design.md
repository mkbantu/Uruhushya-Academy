**Course:** Interactive Web Development  
**Institution:** University of Rwanda - College of Science and Technology, School of ICT  
**Year of Study:** Year 2 - Computer Engineering  
**Group Members:**

- Registration Number: 225029152
- Registration Number: 225031794

**Supervisor / Teacher:** Dr. Eric Hitimana  
**Date:** 18 September 2026

# Uruhushya Academy

## System Design (Architecture, ERD, Data Model)

---

## 1. Introduction

This document defines the technical architecture of the **Uruhushya Academy**
platform: the overall architecture, the components, the
entity-relationship diagram (ERD), and the detailed data model.

---

## 2. System Architecture

### 2.1 Architecture Style

The system uses a **three-tier client-server architecture**:

```
+-------------------+
|  Presentation     |   Browser on phone / tablet / desktop
|  (Frontend)       |   Responsive web app (JavaScript)
+-------------------+
          |
          | HTTPS (JSON)
+-------------------+
|  Application      |   Backend API
|  (Django / FastAPI)|   Business logic, auth, quizzes, certificates
+-------------------+
          |
          | SQL
+-------------------+
|  Data             |   PostgreSQL database
|  (DB + storage)   |   Media storage (photos, certificate PDFs)
+-------------------+
```

**Rationale:** separating the presentation layer from business logic and
data makes each layer independently maintainable and testable — a core
requirement of the assignment.

### 2.2 Components

| Component | Technology (selected) | Responsibility |
| --- | --- | --- |
| Frontend web app | HTML/CSS/JS (React or server-rendered templates) | Pages for learners, staff, verification. |
| Backend API | Django REST Framework | Auth, lessons, quizzes, spaced repetition, check-ins, certificates. |
| Database | PostgreSQL | Persistent storage. |
| Media storage | Local disk / object storage | Learner photos, certificate PDFs. |
| SMS gateway | SMS service provider | Phone verification and notifications. |
| Payment (V1+) | MoMo / Airtel Money APIs | Course fee collection. |

### 2.3 Deployment Diagram (textual)

```
[User Device] --HTTPS--> [Reverse Proxy / Load Balancer (e.g. nginx)]
                              |
                              +--> [Web Server / Backend app]
                                          |
                                          +--> [PostgreSQL]
                                          +--> [Media storage]
                                          +--> [SMS API] (external)
                                          +--> [Payment API] (external)
```

### 2.4 Security Architecture

- All traffic over HTTPS (TLS).
- Passwords hashed (e.g. bcrypt/Argon2).
- JWT-based authentication for the API.
- Role-based access control (Learner / Instructor / School Officer /
  RNP Officer / Admin).
- Uploaded photos validated (type, size) and stored privately.
- Audit log writes for every certificate and admin action.

---

## 3. Entity-Relationship Diagram

### 3.1 Entities and Relationships

Core entities:

1. `User` — all persons on the platform (role: learner/instructor/
   officer/admin).
2. `LearnerProfile` — identity details specific to a learner (national ID,
   photo, liveness status, language).
3. `InstructorProfile` — qualification record of an instructor (see 3.4):
   diplomas, teaching certificate, road-law specialisation, ANPAER/RNP
   registration number, document files, approval status.
3. `Lesson` — a training unit (topic, language, order, content).
4. `Question` — a quiz item with options and correct answer.
5. `QuizAttempt` — a learner's attempt at a quiz.
6. `CheckIn` — a verification event for a learner.
7. `Course` — the overall road-law course (maps to ANPAER syllabus).
8. `Enrollment` — link between learner and course (with progress).
9. `Certificate` — issued completion certificate.
10. `Payment` — course fee records.
11. `AuditLog` — every significant action.

### 3.2 Relationship Summary

- `User` 1—1 `LearnerProfile` (a profile belongs to one user).
- `User` 1—1 `InstructorProfile` (an instructor's qualification record belongs to one user).
- `InstructorProfile` 1—N `CheckIn` (only certified instructors perform check-ins).
- `InstructorProfile` 1—N `Certificate` (each certificate names its instructor).
- `LearnerProfile` 1—N `Enrollment` (a learner can enrol in a course once)
- `Course` 1—N `Enrollment`.
- `Course` 1—N `Lesson`.
- `Lesson` 1—N `Question` (questions tied to lessons/topics).
- `Enrollment` 1—N `QuizAttempt` (one attempt per learner per quiz).
- `LearnerProfile` 1—N `CheckIn`.
- `Enrollment` 1—N `CheckIn` (check-ins belong to a course).
- `Enrollment` 0—1 `Certificate` (a completed course earns one certificate).
- `LearnerProfile` 1—N `Payment`.
- `User` 1—N `AuditLog` (actor).

### 3.3 ERD — Mermaid source

This Mermaid code can be pasted at mermaid.live or in VS Code to render the
diagram image.

```mermaid
erDiagram
    USER ||--|| LEARNER_PROFILE : has
    USER ||--|| INSTRUCTOR_PROFILE : has
    INSTRUCTOR_PROFILE ||--o{ CHECK_IN : performs
    INSTRUCTOR_PROFILE ||--o{ CERTIFICATE : names
    LEARNER_PROFILE ||--o{ ENROLLMENT : enrols
    COURSE ||--o{ ENROLLMENT : contains
    COURSE ||--o{ LESSON : has
    LESSON ||--o{ QUESTION : has
    ENROLLMENT ||--o{ QUIZ_ATTEMPT : records
    LEARNER_PROFILE ||--o{ QUIZ_ATTEMPT : takes
    LEARNER_PROFILE ||--o{ CHECK_IN : undergoes
    ENROLLMENT ||--o{ CHECK_IN : has
    ENROLLMENT ||--o| CERTIFICATE : earns
    LEARNER_PROFILE ||--o{ PAYMENT : pays
    USER ||--o{ AUDIT_LOG : logs

    USER {
        int id PK
        string phone
        string email
        string password_hash
        string role
        datetime created_at
    }
    LEARNER_PROFILE {
        int id PK
        int user_id FK
        string national_id
        string name
        blob photo
        bool liveness_ok
        string language
    }
    COURSE {
        int id PK
        string name
        string syllabus_version
        string price
    }
    ENROLLMENT {
        int id PK
        int learner_profile_id FK
        int course_id FK
        date start_date
        date finish_date
        float progress
        string status
    }
    LESSON {
        int id PK
        int course_id FK
        string title
        string topic
        string language
        int order
        text content
    }
    QUESTION {
        int id PK
        int lesson_id FK
        string text
        text options
        string correct_answer
        string difficulty
        string topic
    }
    QUIZ_ATTEMPT {
        int id PK
        int enrollment_id FK
        int learner_profile_id FK
        int lesson_id FK
        int score
        bool passed
        datetime attempted_at
    }
    CHECK_IN {
        int id PK
        int enrollment_id FK
        int learner_profile_id FK
        string type
        string status
        datetime scheduled_at
        datetime responded_at
        string note
    }
    CERTIFICATE {
        int id PK
        int enrollment_id FK
        string serial
        date issued_on
        string status
        string qr_code
    }
    PAYMENT {
        int id PK
        int learner_profile_id FK
        decimal amount
        string method
        string reference
        string status
        datetime paid_at
    }
    AUDIT_LOG {
        int id PK
        int user_id FK
        string action
        string target
        datetime timestamp
    }
```

---

## 4. Data Model (Tables)

For each table: **PK** = primary key, **FK** = foreign key.

### 4.1 user

| Column | Type | Constraints |
| --- | --- | --- |
| id | integer | PK |
| phone | varchar(15) | UNIQUE, NOT NULL |
| email | varchar(255) | NULL |
| password_hash | varchar(255) | NOT NULL |
| role | varchar(20) | learner/instructor/school_officer/rnp_officer/admin |
| created_at | timestamp | NOT NULL |

### 4.2 learner_profile

| Column | Type | Constraints |
| --- | --- | --- |
| id | integer | PK |
| user_id | integer | FK → user.id |
| national_id | varchar(20) | UNIQUE, NOT NULL |
| name | varchar(150) | NOT NULL |
| photo | bytea / file ref | NOT NULL |
| liveness_ok | boolean | NOT NULL |
| language | varchar(10) | kinyarwanda/english/french |
| created_at | timestamp | NOT NULL |

### 4.3 instructor_profile

| Column | Type | Constraints |
| --- | --- | --- |
| id | integer | PK |
| user_id | integer | FK → user.id, UNIQUE |
| name | varchar(150) | NOT NULL |
| diploma_cert | file ref | NOT NULL (secondary + diploma proof) |
| teaching_cert | file ref | NOT NULL |
| specialisation | varchar(50) | NOT NULL (road_law/technical) |
| anpaer_reg_no | varchar(50) | NOT NULL |
| approved | boolean | NOT NULL |
| approved_by | integer | FK → user.id (School Officer/Admin) |
| approved_at | timestamp | NULL |
| expires_on | date | NULL (certificate/registration expiry) |
| created_at | timestamp | NOT NULL |

> Only rows with `approved = true` and a not-expired qualification are
> considered "certified and active" (FR-45, FR-46).

### 4.4 course

| Column | Type | Constraints |
| --- | --- | --- |
| id | integer | PK |
| name | varchar(150) | NOT NULL |
| syllabus_version | varchar(50) | NOT NULL |
| price | decimal(10,2) | NOT NULL |
| created_at | timestamp | NOT NULL |

### 4.5 enrollment

| Column | Type | Constraints |
| --- | --- | --- |
| id | integer | PK |
| learner_profile_id | integer | FK → learner_profile.id |
| course_id | integer | FK → course.id |
| start_date | date | NOT NULL |
| finish_date | date | NULL |
| progress | float | 0–100 |
| status | varchar(20) | active/completed/suspended |

### 4.6 lesson

| Column | Type | Constraints |
| --- | --- | --- |
| id | integer | PK |
| course_id | integer | FK → course.id |
| title | varchar(200) | NOT NULL |
| topic | varchar(100) | NOT NULL |
| language | varchar(10) | NOT NULL |
| order | integer | NOT NULL |
| content | text | NOT NULL |

### 4.7 question

| Column | Type | Constraints |
| --- | --- | --- |
| id | integer | PK |
| lesson_id | integer | FK → lesson.id |
| text | text | NOT NULL |
| options | jsonb | NOT NULL (array of 4 options) |
| correct_answer | varchar(500) | NOT NULL (hashed ref to option) |
| difficulty | varchar(10) | easy/medium/hard |
| topic | varchar(100) | NOT NULL |
| language | varchar(10) | NOT NULL |

### 4.8 quiz_attempt

| Column | Type | Constraints |
| --- | --- | --- |
| id | integer | PK |
| enrollment_id | integer | FK → enrollment.id |
| learner_profile_id | integer | FK → learner_profile.id |
| lesson_id | integer | FK → lesson.id |
| score | integer | 0–100 |
| passed | boolean | NOT NULL |
| attempted_at | timestamp | NOT NULL |

### 4.9 check_in

| Column | Type | Constraints |
| --- | --- | --- |
| id | integer | PK |
| enrollment_id | integer | FK → enrollment.id |
| learner_profile_id | integer | FK → learner_profile.id |
| instructor_id | integer | FK → instructor_profile.id (nullable for automated checks) |
| type | varchar(20) | photo / live_call |
| status | varchar(20) | scheduled/passed/failed/missed |
| scheduled_at | timestamp | NOT NULL |
| responded_at | timestamp | NULL |
| note | text | NULL |

### 4.10 certificate

| Column | Type | Constraints |
| --- | --- | --- |
| id | integer | PK |
| enrollment_id | integer | FK → enrollment.id, UNIQUE |
| instructor_id | integer | FK → instructor_profile.id |
| serial | varchar(40) | UNIQUE, NOT NULL |
| issued_on | date | NOT NULL |
| status | varchar(20) | valid/revoked |
| qr_code | varchar(255) | NOT NULL |

### 4.11 payment

| Column | Type | Constraints |
| --- | --- | --- |
| id | integer | PK |
| learner_profile_id | integer | FK → learner_profile.id |
| amount | decimal(10,2) | NOT NULL |
| method | varchar(30) | momo/airtel/card |
| reference | varchar(100) | NOT NULL |
| status | varchar(20) | pending/paid/failed/refunded |
| paid_at | timestamp | NULL |

### 4.12 audit_log

| Column | Type | Constraints |
| --- | --- | --- |
| id | integer | PK |
| user_id | integer | FK → user.id |
| action | varchar(200) | NOT NULL |
| target | varchar(200) | NULL |
| timestamp | timestamp | NOT NULL |

---

## 5. Sequence: Issue Certificate

```
Learner     System       Instructor  School Officer     Question Bank
  |            |              |            |                 |
  |--complete-->|             |            |                 |
  |            |--verify all quizzes/checkins-----------------|
  |            |<-----------passed (all)---|                 |
  |<--course complete--|      |            |                 |
  |            |<---final identity check---|                 |
  |            |<-------------issue cert---|                 |
  |            |--generate serial + QR--[generate pdf]       |
  |<--cert downloaded--|      |            |                 |
```

---

## 6. Traceability

| Design artefact | Covers |
| --- | --- |
| Three-tier architecture | NFR-01, NFR-02, NFR-11 |
| Security architecture (HTTPS, hashing, RBAC, audit) | NFR-03, NFR-04, NFR-05, NFR-09, NFR-10 |
| ERD and data model | All data requirements (Section 5 of Document 2) |
| Certificate serial + QR + signature | FR-26, FR-28, FR-29, NFR-09 |