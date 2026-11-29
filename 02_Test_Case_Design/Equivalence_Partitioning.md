# Equivalence Partitioning
## CareerPilot AI — Test Case Design

**Document ID:** EP-CPAI-001  
**Version:** 1.0  
**Date:** 2026-11-29  

---

## Overview

Equivalence Partitioning (EP) divides input data into partitions (classes) where each class is expected to be treated identically by the system. One representative value from each partition is tested.

---

## EP-01: User Registration — Email Field

**Endpoint:** `POST /api/v1/auth/register`

| Partition ID | Class | Representative Value | Expected Outcome |
|---|---|---|---|
| EP-01-V1 | Valid email format | `testuser@gmail.com` | HTTP 201, token returned |
| EP-01-V2 | Valid email with subdomain | `user@mail.college.edu` | HTTP 201, token returned |
| EP-01-I1 | Missing @ symbol | `testusergmail.com` | HTTP 422, validation error |
| EP-01-I2 | Missing domain | `testuser@` | HTTP 422, validation error |
| EP-01-I3 | Empty string | `""` | HTTP 422, validation error |
| EP-01-I4 | Duplicate email (already registered) | `existing@test.com` | HTTP 409, conflict error |

---

## EP-02: User Registration — Password Field

**Endpoint:** `POST /api/v1/auth/register`  
**Rule (Backend):** `min_length=8`

| Partition ID | Class | Representative Value | Expected Outcome |
|---|---|---|---|
| EP-02-V1 | Valid password (≥8 chars) | `SecurePass1` | HTTP 201, success |
| EP-02-V2 | Valid exactly 8 chars | `Passw0rd` | HTTP 201, success |
| EP-02-I1 | Invalid password (<8 chars) | `abc123` | HTTP 422, validation error |
| EP-02-I2 | Empty password | `""` | HTTP 422, validation error |

---

## EP-03: User Registration — Full Name Field

**Rule:** `min_length=2, max_length=255`

| Partition ID | Class | Representative Value | Expected Outcome |
|---|---|---|---|
| EP-03-V1 | Valid name (2-255 chars) | `John Doe` | HTTP 201, success |
| EP-03-I1 | Too short (<2 chars) | `J` | HTTP 422, validation error |
| EP-03-I2 | Empty string | `""` | HTTP 422, validation error |
| EP-03-I3 | Exceeds max (>255 chars) | `"A" * 256` | HTTP 422, validation error |

---

## EP-04: User Registration — Graduation Year

**Rule:** `ge=2020, le=2035`

| Partition ID | Class | Representative Value | Expected Outcome |
|---|---|---|---|
| EP-04-V1 | Valid year within range | `2025` | HTTP 201, success |
| EP-04-I1 | Year before range | `2010` | HTTP 422, validation error |
| EP-04-I2 | Year after range | `2040` | HTTP 422, validation error |
| EP-04-I3 | Non-integer string | `"twenty-twenty"` | HTTP 422, validation error |
| EP-04-N1 | Null/omitted (optional) | `null` / omitted | HTTP 201, success |

---

## EP-05: Resume Upload — File Type

**Endpoint:** `POST /api/v1/resume/upload`

| Partition ID | Class | Representative File | Expected Outcome |
|---|---|---|---|
| EP-05-V1 | Valid PDF file | `resume.pdf` | HTTP 201, analysis returned |
| EP-05-I1 | Text file | `resume.txt` | HTTP 422, rejection |
| EP-05-I2 | Word document | `resume.docx` | HTTP 422, rejection |
| EP-05-I3 | Image file | `photo.jpg` | HTTP 422, rejection |
| EP-05-I4 | No file provided | (empty) | HTTP 422, file required |

---

## EP-06: Job Description Parse — raw_text Field

**Endpoint:** `POST /api/v1/jd/parse`  
**Rule:** `min_length=20`

| Partition ID | Class | Representative Value | Expected Outcome |
|---|---|---|---|
| EP-06-V1 | Valid JD text (≥20 chars) | `"Software Engineer role at Acme Corp requiring Python..."` | HTTP 201, JD stored |
| EP-06-I1 | Too short (<20 chars) | `"Short JD"` | HTTP 422, validation error |
| EP-06-I2 | Empty string | `""` | HTTP 422, validation error |

---

## EP-07: Job Description Parse — title Field

**Rule:** `min_length=2, max_length=255`

| Partition ID | Class | Representative Value | Expected Outcome |
|---|---|---|---|
| EP-07-V1 | Valid title | `"Senior Python Developer"` | HTTP 201, success |
| EP-07-I1 | Too short (<2 chars) | `"X"` | HTTP 422, validation error |
| EP-07-I2 | Empty | `""` | HTTP 422, validation error |

---

## EP-08: Mock Interview Generation — role Field

**Endpoint:** `POST /api/v1/interview/generate`  
**Rule:** `min_length=2, max_length=255`

| Partition ID | Class | Representative Value | Expected Outcome |
|---|---|---|---|
| EP-08-V1 | Valid role | `"Software Engineer"` | HTTP 201, session created |
| EP-08-I1 | Too short (<2 chars) | `"A"` | HTTP 422, validation error |
| EP-08-I2 | Empty | `""` | HTTP 422, validation error |

---

## EP-09: Chat Message — message Field

**Endpoint:** `POST /api/v1/chat/send`  
**Rule:** `min_length=1, max_length=4000`

| Partition ID | Class | Representative Value | Expected Outcome |
|---|---|---|---|
| EP-09-V1 | Valid message | `"How should I prepare for a Python interview?"` | HTTP 201, AI response |
| EP-09-I1 | Empty message | `""` | HTTP 422, validation error |
| EP-09-I2 | Message >4000 chars | `"A" * 4001` | HTTP 422, validation error |

---

## EP-10: Roadmap Progress Update

**Endpoint:** `PATCH /api/v1/roadmap/{id}/progress`  
**Rule:** `ge=0, le=100`

| Partition ID | Class | Representative Value | Expected Outcome |
|---|---|---|---|
| EP-10-V1 | Valid progress | `50` | HTTP 200, updated roadmap |
| EP-10-V2 | Minimum boundary | `0` | HTTP 200, success |
| EP-10-V3 | Maximum boundary | `100` | HTTP 200, success |
| EP-10-I1 | Below minimum | `-1` | HTTP 422, validation error |
| EP-10-I2 | Above maximum | `101` | HTTP 422, validation error |

---

## EP-11: Authentication — Bearer Token

**Applies to all protected endpoints**

| Partition ID | Class | Representative Value | Expected Outcome |
|---|---|---|---|
| EP-11-V1 | Valid unexpired JWT | `"Bearer eyJhbGci..."` | HTTP 200, success |
| EP-11-I1 | No Authorization header | (absent) | HTTP 401, auth required |
| EP-11-I2 | Malformed token | `"Bearer not.a.jwt"` | HTTP 401, auth required |
| EP-11-I3 | Expired token | `"Bearer <expired>"` | HTTP 401, auth required |
| EP-11-I4 | Wrong scheme | `"Basic dXNlcjpwYXNz"` | HTTP 401, auth required |

---

## EP-12: Path Parameter — UUID Format

**Applies to: resume/{id}, jd/{id}, interview/{id}, roadmap/{id}**

| Partition ID | Class | Representative Value | Expected Outcome |
|---|---|---|---|
| EP-12-V1 | Valid UUID v4 | `"550e8400-e29b-41d4-a716-446655440000"` | HTTP 200 or 404 |
| EP-12-I1 | Non-UUID string | `"not-a-uuid"` | HTTP 422, unprocessable |
| EP-12-I2 | Valid UUID, wrong owner | `"<other-user-uuid>"` | HTTP 404, not found |
| EP-12-I3 | Valid UUID format, non-existent | `"00000000-0000-0000-0000-000000000000"` | HTTP 404, not found |

---

*Document end — Equivalence Partitioning v1.0*
