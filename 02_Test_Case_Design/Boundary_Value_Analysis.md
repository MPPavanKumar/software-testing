# Boundary Value Analysis
## CareerPilot AI — Test Case Design

**Document ID:** BVA-CPAI-001  
**Version:** 1.0  
**Date:** 2026-11-29  

---

## Overview

Boundary Value Analysis (BVA) focuses on testing at the edges of valid input ranges. For each bounded field, we test: below-min (invalid), at-min (valid), just-above-min (valid), just-below-max (valid), at-max (valid), above-max (invalid).

---

## BVA-01: Password Length (Registration)

**Rule:** `min_length=8`  
**Endpoint:** `POST /api/v1/auth/register`

| BVA-ID | Input Length | Test Value | Expected Result | Partition |
|---|---|---|---|---|
| BVA-01-01 | 0 (empty) | `""` | HTTP 422 — too short | Invalid |
| BVA-01-02 | 7 (min-1) | `"Passw0r"` | HTTP 422 — too short | Invalid |
| BVA-01-03 | 8 (min) | `"Passw0rd"` | HTTP 201 — success | **Valid boundary** |
| BVA-01-04 | 9 (min+1) | `"Passw0rd1"` | HTTP 201 — success | Valid |
| BVA-01-05 | 100 (well within) | `"P" * 100` | HTTP 201 — success | Valid |

---

## BVA-02: Full Name Length (Registration)

**Rule:** `min_length=2, max_length=255`  
**Endpoint:** `POST /api/v1/auth/register`

| BVA-ID | Input Length | Test Value | Expected Result | Partition |
|---|---|---|---|---|
| BVA-02-01 | 0 (empty) | `""` | HTTP 422 | Invalid |
| BVA-02-02 | 1 (min-1) | `"J"` | HTTP 422 | Invalid |
| BVA-02-03 | 2 (min) | `"Jo"` | HTTP 201 | **Valid min boundary** |
| BVA-02-04 | 3 (min+1) | `"Joe"` | HTTP 201 | Valid |
| BVA-02-05 | 254 (max-1) | `"A" * 254` | HTTP 201 | Valid |
| BVA-02-06 | 255 (max) | `"A" * 255` | HTTP 201 | **Valid max boundary** |
| BVA-02-07 | 256 (max+1) | `"A" * 256` | HTTP 422 | Invalid |

---

## BVA-03: Graduation Year (Registration / Profile Update)

**Rule:** `ge=2020, le=2035`  
**Endpoints:** `POST /api/v1/auth/register`, `PUT /api/v1/auth/profile`

| BVA-ID | Input Value | Expected Result | Partition |
|---|---|---|---|
| BVA-03-01 | `2019` (min-1) | HTTP 422 — out of range | Invalid |
| BVA-03-02 | `2020` (min) | HTTP 201/200 — success | **Valid min boundary** |
| BVA-03-03 | `2021` (min+1) | HTTP 201/200 — success | Valid |
| BVA-03-04 | `2027` (middle) | HTTP 201/200 — success | Valid |
| BVA-03-05 | `2034` (max-1) | HTTP 201/200 — success | Valid |
| BVA-03-06 | `2035` (max) | HTTP 201/200 — success | **Valid max boundary** |
| BVA-03-07 | `2036` (max+1) | HTTP 422 — out of range | Invalid |

---

## BVA-04: Job Description raw_text Length

**Rule:** `min_length=20`  
**Endpoint:** `POST /api/v1/jd/parse`

| BVA-ID | Input Length | Test Value | Expected Result | Partition |
|---|---|---|---|---|
| BVA-04-01 | 0 (empty) | `""` | HTTP 422 | Invalid |
| BVA-04-02 | 19 (min-1) | `"Short JD text here"` | HTTP 422 | Invalid |
| BVA-04-03 | 20 (min) | `"Software job posting"` | HTTP 201 | **Valid min boundary** |
| BVA-04-04 | 21 (min+1) | `"Software job postings"` | HTTP 201 | Valid |
| BVA-04-05 | 500 (well within) | (500-char JD) | HTTP 201 | Valid |

---

## BVA-05: Chat Message Length

**Rule:** `min_length=1, max_length=4000`  
**Endpoint:** `POST /api/v1/chat/send`

| BVA-ID | Input Length | Expected Result | Partition |
|---|---|---|---|
| BVA-05-01 | 0 (empty) | HTTP 422 | Invalid |
| BVA-05-02 | 1 (min) | HTTP 201 — response | **Valid min boundary** |
| BVA-05-03 | 2 (min+1) | HTTP 201 — response | Valid |
| BVA-05-04 | 3999 (max-1) | HTTP 201 — response | Valid |
| BVA-05-05 | 4000 (max) | HTTP 201 — response | **Valid max boundary** |
| BVA-05-06 | 4001 (max+1) | HTTP 422 | Invalid |

---

## BVA-06: Roadmap Progress Percentage

**Rule:** `ge=0, le=100`  
**Endpoint:** `PATCH /api/v1/roadmap/{id}/progress`

| BVA-ID | Input Value | Expected Result | Partition |
|---|---|---|---|
| BVA-06-01 | `-1` (min-1) | HTTP 422 — out of range | Invalid |
| BVA-06-02 | `0` (min) | HTTP 200 — success | **Valid min boundary** |
| BVA-06-03 | `1` (min+1) | HTTP 200 — success | Valid |
| BVA-06-04 | `50` (middle) | HTTP 200 — success | Valid |
| BVA-06-05 | `99` (max-1) | HTTP 200 — success | Valid |
| BVA-06-06 | `100` (max) | HTTP 200 — success | **Valid max boundary** |
| BVA-06-07 | `101` (max+1) | HTTP 422 — out of range | Invalid |

---

## BVA-07: Resume Display Name Rename

**Rule:** `min_length=1, max_length=255`  
**Endpoint:** `PATCH /api/v1/resume/{id}/rename`

| BVA-ID | Input Length | Expected Result | Partition |
|---|---|---|---|
| BVA-07-01 | 0 (empty) | HTTP 422 | Invalid |
| BVA-07-02 | 1 (min) | HTTP 200 — success | **Valid min boundary** |
| BVA-07-03 | 2 (min+1) | HTTP 200 — success | Valid |
| BVA-07-04 | 254 (max-1) | HTTP 200 — success | Valid |
| BVA-07-05 | 255 (max) | HTTP 200 — success | **Valid max boundary** |
| BVA-07-06 | 256 (max+1) | HTTP 422 | Invalid |

---

## BVA-08: Interview Role Field

**Rule:** `min_length=2, max_length=255`  
**Endpoint:** `POST /api/v1/interview/generate`

| BVA-ID | Input Length | Expected Result | Partition |
|---|---|---|---|
| BVA-08-01 | 0 (empty) | HTTP 422 | Invalid |
| BVA-08-02 | 1 (min-1) | HTTP 422 | Invalid |
| BVA-08-03 | 2 (min) | HTTP 201 | **Valid min boundary** |
| BVA-08-04 | 3 (min+1) | HTTP 201 | Valid |
| BVA-08-05 | 255 (max) | HTTP 201 | **Valid max boundary** |
| BVA-08-06 | 256 (max+1) | HTTP 422 | Invalid |

---

## BVA-09: Roadmap Target Role

**Rule:** `min_length=2, max_length=255`  
**Endpoint:** `POST /api/v1/roadmap/generate`

| BVA-ID | Input Length | Expected Result | Partition |
|---|---|---|---|
| BVA-09-01 | 1 (min-1) | HTTP 422 | Invalid |
| BVA-09-02 | 2 (min) | HTTP 201 | **Valid min boundary** |
| BVA-09-03 | 255 (max) | HTTP 201 | **Valid max boundary** |
| BVA-09-04 | 256 (max+1) | HTTP 422 | Invalid |

---

## Summary Table

| BVA Set | Field | Min | Max | Invalid Below | Invalid Above |
|---|---|---|---|---|---|
| BVA-01 | Password | 8 chars | — | 7 chars | — |
| BVA-02 | Full Name | 2 chars | 255 chars | 1 char | 256 chars |
| BVA-03 | Grad Year | 2020 | 2035 | 2019 | 2036 |
| BVA-04 | JD raw_text | 20 chars | — | 19 chars | — |
| BVA-05 | Chat message | 1 char | 4000 chars | 0 chars | 4001 chars |
| BVA-06 | Roadmap progress | 0 | 100 | -1 | 101 |
| BVA-07 | Display name | 1 char | 255 chars | 0 chars | 256 chars |
| BVA-08 | Interview role | 2 chars | 255 chars | 1 char | 256 chars |
| BVA-09 | Roadmap role | 2 chars | 255 chars | 1 char | 256 chars |

---

*Document end — Boundary Value Analysis v1.0*
