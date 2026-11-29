# Scope and Objectives
## CareerPilot AI — Software Testing & Automation Project

**Document ID:** SO-CPAI-001  
**Version:** 1.0  
**Date:** 2026-11-29  

---

## 1. Project Objectives

### Primary Objective
Transform the CareerPilot AI repository into a complete software testing and automation academic portfolio by systematically inspecting, testing, documenting, and automating tests for the existing application — without modifying production code or infrastructure.

### Specific Objectives

| OBJ-ID | Objective | Success Metric |
|---|---|---|
| OBJ-01 | Analyze complete application architecture | PROJECT_ANALYSIS.md with all endpoints, models, and rules |
| OBJ-02 | Create a professional test plan | Test_Plan.md covering all 12 required sections |
| OBJ-03 | Design ≥35 detailed test cases | Functional_Test_Cases.md with all required fields |
| OBJ-04 | Apply 4 testing techniques | EP, BVA, Decision Table, State Transition docs |
| OBJ-05 | Implement Selenium UI automation | ≥10 automated UI tests with POM pattern |
| OBJ-06 | Implement API automation | ≥20 automated API tests with pytest |
| OBJ-07 | Execute tests and document results | Execution_Summary.md with pass/fail/blocked counts |
| OBJ-08 | Identify and report real defects | Defect_Summary.md with severity and status |
| OBJ-09 | Generate a final test report | Final_Test_Report.md with percentages and recommendations |
| OBJ-10 | Create a professional GitHub README | README.md suitable for public portfolio |

---

## 2. Scope

### 2.1 In Scope — Modules

| Module | Backend Endpoints | Frontend Pages | API Tests | UI Tests |
|---|---|---|---|---|
| Authentication | `/auth/register`, `/auth/login`, `/auth/me`, `/auth/profile` | `/login`, `/register`, `/profile` | ✅ | ✅ |
| Dashboard | `/dashboard/summary` | `/dashboard` | ✅ | ✅ |
| Resume Analyzer | `/resume/*` (7 endpoints) | `/resume` | ✅ | ✅ |
| Company Match | `/jd/*`, `/match/*` (6 endpoints) | `/company-match` | ✅ | ✅ |
| Mock Interview | `/interview/*` (7 endpoints) | `/interview` | ✅ | ✅ |
| Learning Roadmap | `/roadmap/*` (5 endpoints) | `/roadmap` | ✅ | ✅ |
| AI Career Copilot | `/chat/*` (4 endpoints) | `/chat` | ✅ | ✅ |
| Analytics | `/analytics/summary` | `/analytics` | ✅ | ✅ |
| User Profile | `/auth/profile` (PUT) | `/profile` | ✅ | ✅ |
| Logout | (client-side) | AppLayout nav | N/A | ✅ |
| Health Check | `/health` | — | ✅ | ❌ |

### 2.2 Out of Scope

| Item | Reason |
|---|---|
| Load / Performance Testing | Academic project scope; infrastructure not configured |
| Penetration Testing | Beyond academic scope; requires specialized tools |
| AI Output Quality | Non-deterministic AI responses cannot be regression tested |
| Cross-browser Testing | Chrome only for academic scope |
| Mobile/Responsive Testing | Out of academic scope |
| Production Database | Safety constraint — never touch prod data |
| Render.com deployment | Do not modify deployment configuration |
| Payment/subscription flows | Not implemented in application |
| Third-party OAuth | Not implemented in application |

---

## 3. Functional Scope Mapping

### 3.1 Authentication Module

| Feature | Testable? | Test Type |
|---|---|---|
| User registration with valid data | ✅ | API + UI |
| Duplicate email rejection (HTTP 409) | ✅ | API |
| Login with valid credentials | ✅ | API + UI |
| Login with invalid credentials (HTTP 401) | ✅ | API + UI |
| Protected endpoint without token (HTTP 401) | ✅ | API |
| Expired/malformed token rejection | ✅ | API |
| Get current user profile (GET /auth/me) | ✅ | API |
| Update profile fields | ✅ | API + UI |
| Logout clears local state | ✅ | UI |

### 3.2 Resume Analyzer Module

| Feature | Testable? | Test Type | Note |
|---|---|---|---|
| Upload valid PDF | ✅ | API + UI | Requires OpenRouter key for AI analysis |
| Upload non-PDF file rejection | ✅ | API + UI | File type validation |
| Upload >5MB file rejection | ✅ | API | Size validation |
| Upload without auth (401) | ✅ | API | Auth enforcement |
| List all resumes | ✅ | API | |
| Get specific resume by ID | ✅ | API | |
| Get resume with invalid UUID (422) | ✅ | API | |
| Rename resume display_name | ✅ | API + UI | |
| Rename with empty name (422) | ✅ | API | |
| Set active resume | ✅ | API + UI | |
| Delete resume | ✅ | API | Careful — only on test data |
| Access other user's resume (401/404) | ✅ | API | Authorization test |

### 3.3 Company Match Module

| Feature | Testable? | Test Type | Note |
|---|---|---|---|
| Parse JD with valid data | ✅ | API + UI | Requires OpenRouter key |
| Parse JD with raw_text < 20 chars (422) | ✅ | API | Validation |
| Parse JD with missing title (422) | ✅ | API | Validation |
| List user JDs | ✅ | API | |
| Get JD by ID | ✅ | API | |
| Delete JD | ✅ | API | Only test data |
| Analyze resume vs JD | ✅ | API + UI | Requires AI key |
| Analyze without resume (uses latest) | ✅ | API | |
| Get match history | ✅ | API | |

### 3.4 Mock Interview Module

| Feature | Testable? | Test Type | Note |
|---|---|---|---|
| Generate interview with role | ✅ | API + UI | Requires AI key |
| Generate with role < 2 chars (422) | ✅ | API | Validation |
| List sessions | ✅ | API | |
| Get session by ID | ✅ | API | |
| Evaluate single answer feedback | ✅ | API | Requires AI key |
| Complete interview session | ✅ | API | |
| Delete session | ✅ | API | Only test data |

### 3.5 Roadmap Module

| Feature | Testable? | Test Type |
|---|---|---|
| Generate roadmap with target_role | ✅ | API + UI |
| Generate with target_role < 2 chars (422) | ✅ | API |
| List roadmaps | ✅ | API |
| Get roadmap by ID | ✅ | API |
| Update progress: valid 0-100 | ✅ | API |
| Update progress: -1 or 101 (422) | ✅ | API |
| Delete roadmap | ✅ | API |

### 3.6 Chat / Copilot Module

| Feature | Testable? | Test Type |
|---|---|---|
| Send message (≥1 char) | ✅ | API + UI |
| Send empty message (422) | ✅ | API |
| Send message > 4000 chars (422) | ✅ | API |
| Get chat history | ✅ | API |
| Get copilot context | ✅ | API |
| Clear chat history | ✅ | API |

### 3.7 Analytics & Dashboard

| Feature | Testable? | Test Type |
|---|---|---|
| Get analytics summary | ✅ | API + UI |
| Get dashboard summary | ✅ | API + UI |
| Verify response structure | ✅ | API |

---

## 4. Constraints

| Constraint | Impact |
|---|---|
| AI endpoints require live OpenRouter API key | Tests that call AI will be BLOCKED if key unavailable |
| Cannot modify production source code | Must test against existing behavior |
| Cannot use production data or accounts | Must use dedicated test accounts and data |
| No server-side logout exists | Logout security gap documented as defect |
| SQLite single-file DB | Test data persists between runs — use timestamp-based emails |

---

## 5. Assumptions

1. The local backend can be started with `uvicorn main:app --reload` from `backend/` directory.
2. The local frontend can be started with `npm run dev` from `frontend/` directory.
3. A valid `.env` file exists with at minimum `DATABASE_URL` and `SECRET_KEY`.
4. At least one valid PDF file is available for upload testing.
5. Chrome browser and ChromeDriver are available for Selenium tests.
6. `OPENROUTER_API_KEY` may or may not be available — tests that require it will be conditionally executed.

---

*Document end — Scope and Objectives v1.0*
