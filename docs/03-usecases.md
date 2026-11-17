**Course:** Interactive Web Development  
**Institution:** University of Rwanda - College of Science and Technology, School of ICT  
**Year of Study:** Year 2 - Computer Engineering  
**Group Members:**

- Registration Number: 225029152
- Registration Number: 225031794

**Supervisor / Teacher:** Dr. Eric Hitimana  
**Date:** 18 September 2026

# Uruhushya Academy

## Use Case Diagrams & Descriptions (UML)

---

## 1. Introduction

This document describes the interactions between actors and the system
using UML use cases. Each use case is described in the standard format so
the diagrams can be reproduced in any UML tool (e.g. StarUML, PlantUML,
draw.io, Visual Paradigm).

---

## 2. Main Use Case Diagram (textual)

The main actors and their use cases:

```
                            +-------------------------------+
                            |   Uruhushya Academy System |
                            +-------------------------------+
```

**LEARNER**
- Register (with national ID + liveness check)
- Verify phone number by SMS
- Log in / recover password
- Study lessons
- Take lesson quiz
- Repeat quiz after failing
- Complete spaced-repetition questions
- Answer a verification check-in
- View own progress
- Pay for course access
- Download certificate
- Verify own certificate

**INSTRUCTOR**
- Manage lesson content
- Manage question bank
- Perform verification check-ins (call / photo review)
- View learner progress reports
- Upload / update own qualification documents (diploma, teaching certificate, ANPAER/RNP registration)
- Verify own certified status

**SCHOOL OFFICER**
- Review check-in results
- Issue certificate
- Revoke certificate
- Export reports

**RNP OFFICER**
- Verify a certificate (read-only)
- View audit trail of a certificate

**ADMINISTRATOR**
- Manage user accounts and roles
- Manage system settings
- View audit logs
- Manage payment records

**VISITOR**
- View public homepage
- Check an RNP theory-test guidance page

---

## 3. Use Case Relationships (UML notation summary)

| Relationship | Example |
| --- | --- |
| **include** | "Take lesson quiz" includes "Verify learner is logged in". |
| **include** | "Issue certificate" includes "Review check-in results" and "Validate course completion". |
| **extend** | "Repeat quiz after failing" extends "Take lesson quiz". |
| **extend** | "Recover password" extends "Log in". |
| **generalization** | School Officer and RNP Officer are types of a general "Staff" actor. |

---

## 4. Detailed Use Case Descriptions

### UC-01 : Register as Learner

| Field | Value |
| --- | --- |
| **Actors** | Visitor, System |
| **Preconditions** | Visitor has a valid national ID and phone number. |
| **Main flow** | 1. Visitor opens registration page. 2. Visitor enters national ID, name, phone number. 3. System validates ID format and uniqueness. 4. System requests a liveness (photo) capture. 5. System sends an SMS code. 6. Visitor enters the code. 7. Visitor sets a password. 8. System creates the account. |
| **Alternate flow** | 4a. Liveness capture fails — visitor retries (max 3 attempts). 6a. Wrong code — SMS resent. 2a. ID already registered — system rejects and offers login/reset. |
| **Postconditions** | Verified learner account created. |
| **Priority** | M |

### UC-02 : Login

| Field | Value |
| --- | --- |
| **Actors** | Learner, System |
| **Preconditions** | Account exists and is verified. |
| **Main flow** | 1. Learner enters phone number and password. 2. System authenticates. 3. System opens learner dashboard. |
| **Alternate flow** | 2a. Invalid credentials — message displayed. 2b. Account suspended — system shows reason and contact. |
| **Postconditions** | Learner sessions opened. |
| **Priority** | M |

### UC-03 : Study Lesson

| Field | Value |
| --- | --- |
| **Actors** | Learner, System |
| **Preconditions** | Learner is logged in and previous lesson passed. |
| **Main flow** | 1. Learner selects a lesson. 2. System displays content in the learner's language. 3. Learner marks lesson complete. 4. System records progress and unlocks quiz. |
| **Alternate flow** | 3a. Learner closes mid-lesson — progress saved; lesson resumes later. |
| **Postconditions** | Lesson progress recorded; quiz unlocked. |
| **Priority** | M |

### UC-04 : Take Lesson Quiz

| Field | Value |
| --- | --- |
| **Actors** | Learner, System |
| **Preconditions** | Lesson completed; quiz not yet passed. |
| **Main flow** | 1. System generates a randomized quiz from the question bank. 2. Learner answers questions. 3. System scores the attempt. 4. If score >= 60%, quiz passed, next lesson unlocks. 5. If below, system delays retake and explains the gap. |
| **Alternate flow** | 4a. Passed — spaced-repetition queue updated with answered questions. 5a. Failed — retake allowed after defined delay. |
| **Postconditions** | Attempt recorded; outcome shown. |
| **Priority** | M |

### UC-05 : Answer Verification Check-in

| Field | Value |
| --- | --- |
| **Actors** | Learner, Instructor, System |
| **Preconditions** | Course in progress; check-in scheduled. |
| **Main flow** | 1. System notifies learner of a check-in. 2. Learner responds within the time window. 3. (a) Automated: photo capture compared to registration photo. (b) Live: Instructor asks a spoken question about road law. 4. Instructor/system records result. |
| **Alternate flow** | 2a. Timeout — recorded as "missed"; warning issued. 3a. Identity mismatch — recorded as "failed"; repeated failures suspend course. |
| **Postconditions** | Check-in result recorded and visible to School Officer. |
| **Priority** | M |

### UC-06 : Issue Certificate

| Field | Value |
| --- | --- |
| **Actors** | School Officer, System |
| **Preconditions** | Course fully completed; all check-ins passed; payment settled. |
| **Main flow** | 1. Officer selects learner. 2. System shows completion summary (lessons, quizzes, check-ins). 3. Officer confirms identity of learner (final check). 4. Officer clicks "Issue". 5. System generates unique serial + certificate PDF with QR code. |
| **Alternate flow** | 3a. Identity cannot be confirmed — certificate blocked. 5a. Serial collision — system regenerates. |
| **Postconditions** | Certificate stored, serial published for verification. |
| **Priority** | M |

### UC-07 : Verify Certificate

| Field | Value |
| --- | --- |
| **Actors** | RNP Officer / School Officer / Anyone (Visitor), System |
| **Preconditions** | Certificate exists; serial known. |
| **Main flow** | 1. User opens verification page. 2. User scans QR or enters serial. 3. System shows status (VALID, ISSUED TO [name], date, school, course) and whether revoked. |
| **Alternate flow** | 3a. Serial not found — system shows "NOT FOUND — possible forgery". 3b. Revoked — system shows "REVOKED" with reason. |
| **Postconditions** | Decision information displayed; verification logged. |
| **Priority** | M |

### UC-08 : Manage Question Bank

| Field | Value |
| --- | --- |
| **Actors** | Instructor, System |
| **Preconditions** | Instructor role assigned. |
| **Main flow** | 1. Instructor adds/edits questions with options and correct answer. 2. Instructor assigns topic, language and difficulty. 3. System stores question. |
| **Alternate flow** | 3a. Duplicate question — system warns. |
| **Postconditions** | Question available to quiz generator. |
| **Priority** | M |

### UC-09 : Revoke Certificate

| Field | Value |
| --- | --- |
| **Actors** | School Officer, System |
| **Preconditions** | Certificate issued; reason recorded (e.g. fraud discovered). |
| **Main flow** | 1. Officer selects certificate. 2. Officer enters reason. 3. System marks certificate REVOKED and logs the action. |
| **Postconditions** | Verification page shows REVOKED. |
| **Priority** | S |

### UC-10 : Manage Accounts (Administrator)

| Field | Value |
| --- | --- |
| **Actors** | Administrator, System |
| **Preconditions** | Administrator logged in. |
| **Main flow** | 1. Admin lists users by role. 2. Admin creates, edits, suspends or deletes accounts. 3. System logs every action. |
| **Postconditions** | Accounts updated; audit trail complete. |
| **Priority** | M |

### UC-11 : Approve Instructor Qualification (Administrator / School Officer)

| Field | Value |
| --- | --- |
| **Actors** | Instructor, School Officer / Administrator, System |
| **Preconditions** | Instructor account exists; qualification documents uploaded. |
| **Main flow** | 1. Instructor uploads diploma, teaching certificate, and ANPAER/RNP registration number. 2. Officer/Admin reviews documents against the RNP requirement (secondary + diploma + teaching certificate, road-law specialisation). 3. Officer/Admin approves. 4. System marks instructor "certified and active". |
| **Alternate flow** | 3a. Documents missing or expired — request re-upload. 4a. Certificate/registration later expires — instructor automatically deactivated from teaching duties. |
| **Postconditions** | Instructor can perform check-ins and be named on certificates (FR-46, FR-47). |
| **Priority** | M |

---

## 5. Use Case Diagram — PlantUML source

The following PlantUML code reproduces the main use case diagram. It can be
pasted at plantuml.com or in any UML tool to generate the image.

```
@startuml
left to right direction
actor "Visitor" as V
actor "Learner" as L
actor "Instructor" as I
actor "School Officer" as S
actor "RNP Officer" as R
actor "Administrator" as A

rectangle "Online Road-Law Training System" {
  usercase "Register (ID + liveness)" as UC1
  usercase "Study lessons" as UC2
  usercase "Take quiz" as UC3
  usercase "Spaced repetition" as UC4
  usercase "Answer check-in" as UC5
  usercase "Issue certificate" as UC6
  usercase "Verify certificate" as UC7
  usercase "Manage question bank" as UC8
  usercase "Revoke certificate" as UC9
  usercase "Manage accounts" as UC10
  usercase "Approve instructor qualification" as UC11
}

V --> UC1
L --> UC1
L --> UC2
L --> UC3
L --> UC4
L --> UC5
I --> UC5
I --> UC8
I --> UC11
S --> UC6
S --> UC9
S --> UC11
R --> UC7
A --> UC10
A --> UC11
@enduml
```

---

## 6. Diagram Description (for report submission)

The main use case diagram shows five direct actors (Learner, Instructor,
School Officer, RNP Officer, Administrator) and one indirect actor
(Visitor). The central system block contains the eleven core use cases above.

- The **Learner** is the most active actor and participates in the core
  training loop: register, study, quiz, spaced repetition, check-in.
- The **Instructor** participates indirectly in the learning loop through
  check-ins and owns the question bank.
- The **School Officer** owns the certificate lifecycle (issue/revoke).
- The **RNP Officer** has read-only verification of certificates — a key
  trust relationship with the national authority.
- The **Administrator** manages the platform itself.

---

## 7. Traceability

Each use case is traced to its functional requirements (Document 2):

| Use Case | Requirements |
| --- | --- |
| UC-01 | FR-01 … FR-07 |
| UC-02 | FR-05, FR-06 |
| UC-03 | FR-08 … FR-12 |
| UC-04 | FR-13 … FR-19 |
| UC-05 | FR-20 … FR-24 |
| UC-06 | FR-25 … FR-31 |
| UC-07 | FR-28 … FR-30 |
| UC-08 | FR-13, FR-14 |
| UC-09 | FR-31 |
| UC-10 | FR-32 … FR-37 |
| UC-11 | FR-43 … FR-49 |