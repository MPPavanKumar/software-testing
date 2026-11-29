# Decision Table Testing
## CareerPilot AI — Test Case Design

**Document ID:** DT-CPAI-001  
**Version:** 1.0  
**Date:** 2026-11-29  

---

## Overview

Decision Table Testing maps combinations of input conditions to expected system actions. Each column represents one rule (test case). Y=Yes/True/Valid, N=No/False/Invalid, —=Does Not Apply.

---

## DT-01: User Login Decision Table

**Endpoint:** `POST /api/v1/auth/login`

### Conditions

| Condition | R1 | R2 | R3 | R4 |
|---|---|---|---|---|
| Email is valid format | Y | N | Y | Y |
| Email exists in DB | Y | — | N | Y |
| Password matches | Y | — | — | N |

### Actions

| Action | R1 | R2 | R3 | R4 |
|---|---|---|---|---|
| Return HTTP 200 + JWT | ✅ | ❌ | ❌ | ❌ |
| Return HTTP 422 (validation) | ❌ | ✅ | ❌ | ❌ |
| Return HTTP 401 (invalid creds) | ❌ | ❌ | ✅ | ✅ |

### Test Cases Generated

| TC-ID | Rule | Test Input | Expected HTTP |
|---|---|---|---|
| DT-01-R1 | R1 — All valid | Registered email + correct password | 200 |
| DT-01-R2 | R2 — Invalid email format | `notanemail` + any password | 422 |
| DT-01-R3 | R3 — Email not in DB | `unknown@test.com` + any password | 401 |
| DT-01-R4 | R4 — Wrong password | Registered email + wrong password | 401 |

---

## DT-02: User Registration Decision Table

**Endpoint:** `POST /api/v1/auth/register`

### Conditions

| Condition | R1 | R2 | R3 | R4 | R5 |
|---|---|---|---|---|---|
| Email is valid format | Y | N | Y | Y | Y |
| Email is unique (not in DB) | Y | — | N | Y | Y |
| Password ≥ 8 chars | Y | — | — | N | Y |
| full_name ≥ 2 chars | Y | — | — | — | N |

### Actions

| Action | R1 | R2 | R3 | R4 | R5 |
|---|---|---|---|---|---|
| HTTP 201 + user + token | ✅ | ❌ | ❌ | ❌ | ❌ |
| HTTP 422 validation error | ❌ | ✅ | ❌ | ✅ | ✅ |
| HTTP 409 email conflict | ❌ | ❌ | ✅ | ❌ | ❌ |

---

## DT-03: Resume Upload Decision Table

**Endpoint:** `POST /api/v1/resume/upload`

### Conditions

| Condition | R1 | R2 | R3 | R4 | R5 |
|---|---|---|---|---|---|
| Auth token present and valid | Y | N | Y | Y | Y |
| File is provided | Y | — | N | Y | Y |
| File is PDF type | Y | — | — | N | Y |
| File size ≤ 5 MB | Y | — | — | — | N |

### Actions

| Action | R1 | R2 | R3 | R4 | R5 |
|---|---|---|---|---|---|
| HTTP 201 + analysis | ✅ | ❌ | ❌ | ❌ | ❌ |
| HTTP 401 unauthorized | ❌ | ✅ | ❌ | ❌ | ❌ |
| HTTP 422 file required | ❌ | ❌ | ✅ | ❌ | ❌ |
| HTTP 422 invalid file type | ❌ | ❌ | ❌ | ✅ | ❌ |
| HTTP 413 or 422 size exceeded | ❌ | ❌ | ❌ | ❌ | ✅ |

---

## DT-04: Job Match Analyze Decision Table

**Endpoint:** `POST /api/v1/match/analyze`  
**Body:** `{resume_id, jd_id, raw_jd_text}`

### Conditions

| Condition | R1 | R2 | R3 | R4 | R5 |
|---|---|---|---|---|---|
| Authenticated | Y | N | Y | Y | Y |
| resume_id provided | Y | — | N | Y | Y |
| User has an active resume | Y | — | — | N | Y |
| jd_id or raw_jd_text provided | Y | — | Y | — | N |

### Actions

| Action | R1 | R2 | R3 | R4 | R5 |
|---|---|---|---|---|---|
| HTTP 201 + match result | ✅ | ❌ | ❓* | ❌ | ❌ |
| HTTP 401 unauthorized | ❌ | ✅ | ❌ | ❌ | ❌ |
| HTTP 404 — resume not found | ❌ | ❌ | — | ✅ | ❌ |
| HTTP 422 — JD data missing | ❌ | ❌ | ❌ | ❌ | ✅ |

*R3: If no resume_id, service falls back to user's latest/active resume

---

## DT-05: Protected Endpoint Access Decision Table

**Applies to all 24 protected endpoints**

### Conditions

| Condition | R1 | R2 | R3 | R4 |
|---|---|---|---|---|
| Authorization header present | Y | N | Y | Y |
| Token is valid JWT | Y | — | N | Y |
| Token belongs to existing active user | Y | — | — | N |

### Actions

| Action | R1 | R2 | R3 | R4 |
|---|---|---|---|---|
| Proceed to endpoint logic | ✅ | ❌ | ❌ | ❌ |
| HTTP 401 — missing header | ❌ | ✅ | ❌ | ❌ |
| HTTP 401 — invalid/expired token | ❌ | ❌ | ✅ | ❌ |
| HTTP 401 — user not found/inactive | ❌ | ❌ | ❌ | ✅ |

---

## DT-06: Interview Generation Decision Table

**Endpoint:** `POST /api/v1/interview/generate`

### Conditions

| Condition | R1 | R2 | R3 | R4 |
|---|---|---|---|---|
| Authenticated | Y | N | Y | Y |
| role field ≥ 2 chars | Y | — | N | Y |
| OpenRouter API key valid | Y | — | — | N |

### Actions

| Action | R1 | R2 | R3 | R4 |
|---|---|---|---|---|
| HTTP 201 + 5-question session | ✅ | ❌ | ❌ | ❌ |
| HTTP 401 unauthorized | ❌ | ✅ | ❌ | ❌ |
| HTTP 422 validation error | ❌ | ❌ | ✅ | ❌ |
| HTTP 502/500 AI error | ❌ | ❌ | ❌ | ✅ |

---

## DT-07: Roadmap Progress Update Decision Table

**Endpoint:** `PATCH /api/v1/roadmap/{id}/progress`

### Conditions

| Condition | R1 | R2 | R3 | R4 | R5 |
|---|---|---|---|---|---|
| Authenticated | Y | N | Y | Y | Y |
| roadmap_id exists and owned by user | Y | — | N | Y | Y |
| progress_percentage in [0, 100] | Y | — | — | — | — |
| progress_percentage = -1 | — | — | — | Y | — |
| progress_percentage = 101 | — | — | — | — | Y |

### Actions

| Action | R1 | R2 | R3 | R4 | R5 |
|---|---|---|---|---|---|
| HTTP 200 + updated roadmap | ✅ | ❌ | ❌ | ❌ | ❌ |
| HTTP 401 unauthorized | ❌ | ✅ | ❌ | ❌ | ❌ |
| HTTP 404 not found | ❌ | ❌ | ✅ | ❌ | ❌ |
| HTTP 422 validation error | ❌ | ❌ | ❌ | ✅ | ✅ |

---

*Document end — Decision Table Testing v1.0*
