# State Transition Testing
## CareerPilot AI — Test Case Design

**Document ID:** ST-CPAI-001  
**Version:** 1.0  
**Date:** 2026-11-29  

---

## Overview

State Transition Testing models system behavior as a set of states and transitions between them. It is used when the system behavior depends on past events (history of inputs).

---

## STD-01: User Authentication State Machine

### States

| State ID | State Name | Description |
|---|---|---|
| S0 | Unauthenticated | No token; user is on /login or /register |
| S1 | Authenticated | Valid JWT stored; user can access protected routes |
| S2 | Session Expired | JWT has expired (30 min); next protected request → 401 |

### Transitions

| Transition | From State | Event / Action | To State | Expected Result |
|---|---|---|---|---|
| T1 | S0 | POST /auth/register (valid data) | S1 | 201, JWT issued, redirect to /dashboard |
| T2 | S0 | POST /auth/login (valid credentials) | S1 | 200, JWT issued, redirect to /dashboard |
| T3 | S0 | POST /auth/login (invalid credentials) | S0 | 401, stays on login page |
| T4 | S0 | Access protected route directly | S0 | 401, redirect to /login |
| T5 | S1 | Logout button clicked | S0 | Token cleared, redirect to /login |
| T6 | S1 | Access any protected endpoint (valid token) | S1 | 200, action proceeds |
| T7 | S1 | 30 minutes elapse (token expiry) | S2 | — |
| T8 | S2 | Access protected endpoint (expired token) | S0 | 401, redirect to /login |
| T9 | S2 | POST /auth/login (valid credentials) | S1 | 200, new JWT issued |

### State Transition Test Cases

| TC-ID | From | Event | Expected To | Test Steps |
|---|---|---|---|---|
| ST-01-T1 | S0 | Register with valid data | S1 | POST /auth/register with valid payload → verify 201 + token |
| ST-01-T2 | S0 | Login with valid credentials | S1 | POST /auth/login → verify 200 + token |
| ST-01-T3 | S0 | Login with wrong password | S0 | POST /auth/login with bad pw → verify 401 |
| ST-01-T4 | S0 | GET /auth/me without token | S0 | No header → verify 401 |
| ST-01-T5 | S1 | GET /auth/me with valid token | S1 | Valid header → verify 200 + user data |
| ST-01-T6 | S1 | Logout (UI) | S0 | Click logout → verify localStorage cleared, redirected |
| ST-01-T7 | S2 | GET /dashboard/summary with expired token | S0 | Expired JWT → verify 401 |

---

## STD-02: Interview Session State Machine

### States

| State ID | State Name | Description |
|---|---|---|
| S0 | No Session | User has no active interview session |
| S1 | Session Created (Pending) | Questions generated, no answers submitted yet |
| S2 | In Progress | At least one question answered/evaluated |
| S3 | Completed | Session marked complete, final report generated |

### Transitions

| Transition | From | Event | To | Expected Outcome |
|---|---|---|---|---|
| T1 | S0 | POST /interview/generate | S1 | 201, session with 5 questions, status=pending |
| T2 | S1 | POST /interview/{id}/evaluate-question | S2 | 200, question feedback added, status=in_progress |
| T3 | S2 | POST /interview/{id}/evaluate-question (more) | S2 | 200, stays in_progress |
| T4 | S2 | POST /interview/{id}/complete | S3 | 200, final scores calculated |
| T5 | S3 | GET /interview/{id} | S3 | 200, session with final report |
| T6 | S3 | DELETE /interview/{id} | S0 | 200, session removed |
| T7 | S1 | DELETE /interview/{id} | S0 | 200, session removed without completing |

### State Transition Test Cases

| TC-ID | From | Event | Expected To | Test Steps |
|---|---|---|---|---|
| ST-02-T1 | S0 | Generate session (valid role) | S1 | POST /interview/generate → verify 201, 5 questions |
| ST-02-T2 | S1 | Evaluate question 1 | S2 | POST /{id}/evaluate-question → verify feedback returned |
| ST-02-T3 | S2 | Complete session | S3 | POST /{id}/complete → verify overall_score present |
| ST-02-T4 | S3 | GET session | S3 | GET /{id} → verify status=completed, scores present |
| ST-02-T5 | S3 | Delete completed session | S0 | DELETE /{id} → verify 200 message |

---

## STD-03: Resume Active Status State Machine

### States

| State ID | State Name | Description |
|---|---|---|
| S0 | No Resumes | User has not uploaded any resume |
| S1 | One Resume (Active) | Exactly one resume; it is auto-set as active |
| S2 | Multiple Resumes, One Active | Multiple resumes; exactly one is active |
| S3 | Resume Deleted | Resume removed; active status may change |

### Transitions

| Transition | From | Event | To | Expected Outcome |
|---|---|---|---|---|
| T1 | S0 | Upload first resume | S1 | First resume auto-set as is_active=true |
| T2 | S1 | Upload second resume | S2 | New resume inactive; first still active |
| T3 | S2 | PATCH /{id}/set-active on inactive | S2 | Chosen becomes active; all others become inactive |
| T4 | S2 | DELETE active resume | S2 or S1 | Active deleted; another may not auto-activate |
| T5 | S1 | DELETE the only resume | S0 | No resumes; GET /resume/latest returns null |

### State Transition Test Cases

| TC-ID | From | Event | Expected To | Verification |
|---|---|---|---|---|
| ST-03-T1 | S0 | Upload resume_1.pdf | S1 | GET /resume/latest → is_active=true |
| ST-03-T2 | S1 | Upload resume_2.pdf | S2 | GET /resume/analyses → resume_2 is_active=false |
| ST-03-T3 | S2 | Set resume_2 as active | S2 | GET /resume/analyses → only resume_2 is_active=true |
| ST-03-T4 | S1 | Delete only resume | S0 | GET /resume/latest → null |

---

## STD-04: Roadmap Status State Machine

### States

| State ID | State Name | Description |
|---|---|---|
| S0 | No Roadmap | User has not generated a roadmap |
| S1 | Active | Roadmap generated, progress < 100 |
| S2 | Completed | Progress = 100 or status set to "completed" |
| S3 | Archived | Status set to "archived" |

### Transitions

| Transition | From | Event | To |
|---|---|---|---|
| T1 | S0 | POST /roadmap/generate | S1 |
| T2 | S1 | PATCH progress (0–99) | S1 |
| T3 | S1 | PATCH progress = 100 OR status=completed | S2 |
| T4 | S2 | PATCH status=archived | S3 |
| T5 | S1/S2/S3 | DELETE roadmap | S0 |

---

*Document end — State Transition Testing v1.0*
