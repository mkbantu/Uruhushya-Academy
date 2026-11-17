**Course:** Interactive Web Development  
**Institution:** University of Rwanda — College of Science and Technology, School of ICT (Computer and Software Engineering Department, Nyarugenge Campus)  
**Year of Study:** Year 2 — Computer Engineering  
**Group Members:**

- Registration Number: 225029152
- Registration Number: 225031794

**Supervisor / Teacher:** Dr. Eric Hitimana  
**Date:** 18 September 2026

# Uruhushya Academy

## Project Description

---

## 1. Introduction

Rwanda is reforming the way driving licences are obtained. Under the new
regulations introduced by the Rwanda National Police (RNP), starting
September 2026, every candidate must present a certificate from a driving
school confirming that they completed the required road-law training
*before* they are allowed to sit the official theory test at an accredited
RNP test centre.

This reform was introduced to fight fake certificates and to raise the
quality of driver training. However, it introduced a new problem: because
the certificate can only be obtained by sitting in a physical classroom for
a fixed period (often three months), it is effectively impossible for people
who work long or irregular hours — such as truck drivers, nurses, security
guards and market workers — to obtain the required road-law training.

**Uruhushya Academy** is an online learning platform that delivers the exact
road-law curriculum required by the RNP, but from any device, at any time.
It makes self-study verifiable and trustworthy using a system of
identity-verified checkpoints, continuous assessment and a nationally
accepted certificate — so that a worker can study at 2 a.m. after their
shift, and still receive a certificate that the RNP will accept on exam day.

---

## 2. Problem Statement

Two problems exist side by side in Rwanda's driver licensing system:

1. **Fake certificates.** There is no reliable, centralised way to verify
   that a person actually completed road-law training. This is what the
   September 2026 reform tries to solve by requiring school certificates.

2. **The "classroom only" requirement excludes working people.** The reform
   ties the proof of training to physical classroom attendance. People who
   work 24/7-style schedules cannot attend fixed classroom sessions, so they
   either cannot get a licence at all or are forced to buy a fraudulent
   certificate — recreating the exact problem the reform was meant to solve.

The reform conflates *attendance* with *learning*. A person can sit in a
classroom for three months and learn nothing; a person can study alone,
consistently, with verifiable progress, and learn everything. The system
currently has no way to recognise the second kind of learner.

---

## 3. Project Description

**Uruhushya Academy** is a web-based e-learning system for the road-law
(theory) part of driver training in Rwanda. It is accessed through a
browser on a computer, tablet or mobile phone, and is designed for
learners who cannot attend a physical classroom because of work, distance
or family obligations.

The system is divided into six functional modules:

| Module | What it does |
| --- | --- |
| **1. Registration & Identity** | The learner creates an account using their national ID number and a liveness (photo) check, so the account belongs to the real person. |
| **2. Lessons** | The road-law course content — traffic signs, road rules, signals, penalties — organised in lessons that match the RNP theory test syllabus. |
| **3. Assessment** | Randomized quizzes after every lesson. A quiz must be passed to unlock the next lesson (blocking checkpoint). |
| **4. Spaced Repetition** | Questions previously answered return days later, forcing long-term memory instead of short-term cramming. |
| **5. Verification Check-ins** | Random live check-ins by an instructor (voice or video question confirmed against the learner's photo), so cheating is always risky. |
| **6. Certificate & Verification** | On completion, the school issues a certificate with a unique serial number. Anyone — including RNP officers at the test centre — can verify it online on the platform. |

### 3.1 Instructor Qualification Requirements

The September 2026 reform was written for the **physical classroom**: it
requires road-law lessons to be *taught by certified instructors* in a
school environment. Uruhushya Academy keeps that requirement intact — it
only changes the *room*, not the teacher:

- **Certified road-law instructors.** Every instructor who prepares, reviews
  or teaches the road-law content on the platform must meet the RNP/ANPAER
  requirement: at minimum **secondary school + a diploma + a teaching
  certificate**, specialised in **road law**.
- **Employed by a licensed school.** Instructors on the platform are staff
  of the ANPAER-accredited partner school, exactly as in the physical
  classroom.
- **Named on certificates.** Each learner's certificate records which
  certified instructor delivered and verified their training, so RNP can
  trace every certificate back to a qualified teacher.
- **Qualification records kept by the system.** The platform stores each
  instructor's diploma, teaching certificate and ANPAER/RNP registration,
  and only certified instructors are allowed to perform check-ins or issue
  the confirmation required for a certificate.

This is how the platform answers the reform's core question — *who teaches
these lessons?* — with the same answer a classroom gives: **a certified,
registered road-law instructor at a licensed school.**

**Workflow of the system:**

1. The learner registers and is identity-verified.
2. The learner studies lessons at their own pace, at any hour.
3. Quizzes and spaced-repetition questions track genuine progress.
4. When the course is complete, the partner driving school's officer
   confirms the learner's identity once more.
5. The school issues the numbered certificate.
6. The learner presents the certificate (with its serial number) when
   applying for the official RNP theory test — exactly as the regulations
   require, and the RNP officer can verify it online.

The system therefore does not replace the RNP theory test: it replaces the
*classroom requirement* that currently blocks working people, while keeping
the verification that the reform wanted.

---

## 4. Project Idea

**Uruhushya Academy** is a web platform that offers the nationally approved
road-law course in a fully online, self-paced format, with verification
built into the learning process itself:

- **Identity-verified account creation** (national ID number + liveness
  check), so the person being trained is the person named on the account.
- **Structured, nationally approved road-law lessons** matching the RNP
  theory test syllabus (traffic signs, road rules, signals, penalties).
- **Continuous assessment** — randomized quizzes after each lesson that
  must be passed to unlock the next stage (blocking checkpoints).
- **Spaced repetition** — questions reappear on later days so recalling the
  answer months later is required, not just cramming.
- **Random live verification check-ins** — a supervisor or the system asks
  the learner an identity-verified question at random moments, so cheating
  is never safe, because it could always be caught.
- **A verifiable completion certificate** with a unique serial number that
  the RNP test-centre officer can check online, proving the learner
  completed the required training.

The platform works with the existing legal framework rather than against
it: certificates are issued through a partnership with an ANPAER-accredited
driving school, under that school's licence, in full compliance with the
RNP rules.

---

## 5. Objectives

### 5.1 Overall Objective

To build a platform that makes Rwandan road-law training accessible to all
workers while making the resulting certificate more trustworthy than a
classroom attendance paper.

### 5.2 Specific Objectives

1. To analyse the current RNP / ANPAER road-law training and certification
   requirements.
2. To design a self-paced online learning model whose completion cannot
   reasonably be faked.
3. To develop a web platform implementing that model (lessons, quizzes,
   spaced repetition, identity verification, certificate generation).
4. To integrate the platform with the certificate requirements of the RNP
   theory test application process.
5. To test and evaluate the platform with real learners.

---

## 6. Stakeholders

| Stakeholder | Role in the system |
| --- | --- |
| **Learner (student)** | Studies the road-law course online and obtains the certificate. |
| **RNP (Rwanda National Police)** | Officially recognised authority that sets the theory test and accepts training certificates. |
| **ANPAER** | The association that licenses and monitors driving schools. |
| **Partner driving school** | An ANPAER-accredited school that issues the certificate under its licence. |
| **Instructor / Trainer** | Prepares materials, reviews progress, and performs random live check-ins. |
| **Examiner (RNP test centre)** | Verifies the learner's certificate before allowing the theory test. |
| **Platform administrator** | Manages users, certificates, and system integrity. |

> Note: In the assignment, "student" is used in two senses. To avoid
> confusion: (1) **learners** are the people training to drive, and
> (2) the *project students* are the authors of this proposal.

---

## 7. Scope

### 7.1 In Scope

- Online registration and identity verification for learners.
- The road-law course content structured by the official syllabus.
- Quizzes, blocking checkpoints, and spaced repetition.
- Certificate generation with a verifiable serial number.
- A certificate verification page for RNP officers and employers.
- A dashboard for the partner driving school to monitor learners.
- An administration panel for platform management.

### 7.2 Out of Scope (for this version)

- The RNP theory test itself (this is conducted by the RNP at accredited
  test centres and is outside the platform).
- Practical (behind-the-wheel) driving training.
- Theoretical test results management for other schools.
- Direct ANPAER / RNP accreditation of the platform (targeted later; the
  first version works through a partner school).

---

## 8. Expected Benefits

- **For 24/7 workers:** the ability to complete the required road-law
  training legally, from a phone, at any hour, without losing work time.
- **For road safety:** verifiable learning, meaning fewer "certificate
  buyers" who actually know nothing about road law.
- **For driving schools:** a new channel to enrol and serve more learners
  at lower cost, and digital records instead of paper.
- **For RNP / ANPAER:** a transparent, auditable trail of who trained, when,
  and with what progress — far easier to trust than a paper certificate.

---

## 9. Feasibility Summary

- **Technical:** Feasible. The platform uses widely available web
  technologies (Python, Django/FastAPI, PostgreSQL, mobile-friendly
  frontend) that can be hosted in Rwanda.
- **Economic:** Feasible. The cost is a one-time build plus hosting; revenue
  comes from course fees paid by learners. It is cheaper than classroom
  training for both school and learner.
- **Legal:** Feasible *through partnership*. Full compliance is achieved by
  issuing certificates via an ANPAER-accredited partner school, in line with
  the September 2026 reform.
- **Social:** Highly feasible. The demand is proven: workers currently can
  only choose between losing work time to sit in class or buying fake
  certificates. The platform removes that forced choice.

---

## 10. Project Structure

This project is delivered as the following documents:

1. **Project Description** (this document)
2. Requirements Specification
3. Use Case Diagrams & Descriptions
4. System Design (architecture, ERD, data model)
5. Technology Stack Justification
6. Development Plan & Timeline
7. Risk Analysis & Accreditation Strategy
8. Glossary & References

These documents together form the full study assignment.