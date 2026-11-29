# Test Plan
## CareerPilot AI — Software Testing & Automation Project

**Document ID:** TP-CPAI-001  
**Version:** 1.0  
**Date:** 2026-11-29  
**Status:** Active  
**Author:** Software Testing Team  

---

## 1. Introduction

This Test Plan defines the testing strategy, scope, resources, schedule, and deliverables for the **CareerPilot AI** application — an AI-Powered Placement Readiness Platform. The goal is to establish a systematic testing approach that ensures quality, reliability, security, and usability of the application.

This document is to be read in conjunction with:
- `PROJECT_ANALYSIS.md` — Architecture and functionality discovery
- `Scope_and_Objectives.md` — Detailed scope breakdown
- `Testing_Strategy.md` — Methodology and techniques

---

## 2. Project Overview

| Attribute | Detail |
|---|---|
| **Application** | CareerPilot AI |
| **Type** | AI-powered full-stack web application |
| **Backend** | FastAPI 0.115 / Python 3.13 |
| **Frontend** | React 19 / TypeScript / Vite 8 |
| **Database** | SQLite (dev) / PostgreSQL 16 (prod) |
| **AI Provider** | OpenRouter API (google/gemma-4-26b-a4b-it:free) |
| **Auth** | JWT HS256 (30-min expiry) |
| **Deployment** | Render.com |
| **Repo Path** | `h:\software_testing` |

### Application Modules

1. User Authentication (Register / Login / Profile / Logout)
2. Dashboard
3. Resume Analyzer (Upload, Manage, ATS Score)
4. Company Match (JD Parse, Resume–JD Match, Skill Gap)
5. Mock Interview (Generate, Evaluate, Complete)
6. Learning Roadmap (Generate, Progress, History)
7. AI Career Copilot (Chat, History, Context)
8. Analytics (Placement Readiness Summary)
9. User Profile (View / Update)

---

## 3. Testing Objectives

1. Verify all 28 API endpoints respond correctly for valid and invalid inputs.
2. Confirm JWT authentication is enforced on all protected routes.
3. Validate all Pydantic input schemas reject invalid data with correct HTTP codes.
4. Verify resume upload accepts PDF files and correctly rejects non-PDF/oversized files.
5. Ensure inter-module data integrity (e.g., resume ID used in match, match ID used in roadmap).
6. Validate frontend route guards prevent unauthorized access.
7. Confirm security headers are present on all responses.
8. Identify and document any defects found during testing.
9. Automate regression coverage for auth and core API endpoints.
10. Automate UI smoke tests for critical user journeys.

---

## 4. Testing Scope

### In Scope

| Module | Functional Testing | API Testing | UI Automation | Techniques Applied |
|---|---|---|---|---|
| Authentication | ✅ | ✅ | ✅ | EP, BVA, DT, ST |
| Dashboard | ✅ | ✅ | ✅ | EP |
| Resume Analyzer | ✅ | ✅ | ✅ | EP, BVA, DT |
| Company Match | ✅ | ✅ | ✅ | EP, BVA, DT |
| Mock Interview | ✅ | ✅ | ✅ | EP, ST |
| Learning Roadmap | ✅ | ✅ | ✅ | EP, BVA |
| AI Career Copilot | ✅ | ✅ | ✅ | EP, BVA |
| Analytics | ✅ | ✅ | ✅ | EP |
| User Profile | ✅ | ✅ | ✅ | EP, BVA |
| Logout | ✅ | N/A | ✅ | ST |
| Security Headers | ✅ | ✅ | ❌ | Manual |
| CORS Policy | ✅ | ✅ | ❌ | Manual |

### Out of Scope

- Performance/load testing (not required for academic portfolio)
- Penetration testing (beyond defect observation)
- Database internals / migration script testing
- OpenRouter AI model accuracy / output quality validation
- Mobile responsiveness testing
- Cross-browser compatibility testing (Chrome only for Selenium)
- Production data modification

---

## 5. Functional Requirements (Verified from Source)

| FR-ID | Requirement | Source |
|---|---|---|
| FR-01 | User can register with valid email, password (≥8 chars), and full_name (≥2 chars) | `schemas/auth.py` |
| FR-02 | Duplicate email registration returns HTTP 409 | `services/auth_service.py` |
| FR-03 | User can log in with valid credentials and receives JWT | `routers/auth.py` |
| FR-04 | Invalid login credentials return HTTP 401 | `services/auth_service.py` |
| FR-05 | All protected endpoints return 401 when Authorization header is missing | `middleware/auth_middleware.py` |
| FR-06 | User can upload a PDF resume and receive AI analysis | `routers/resume.py` |
| FR-07 | First uploaded resume is automatically set as active | `services/resume_service.py` |
| FR-08 | User can list all their resume analyses | `routers/resume.py` |
| FR-09 | User can rename a resume's display_name | `routers/resume.py` |
| FR-10 | User can set any resume as active (others become inactive) | `routers/resume.py` |
| FR-11 | User can delete a resume analysis | `routers/resume.py` |
| FR-12 | User can parse and store a job description | `routers/job.py` |
| FR-13 | User can analyze their resume against a JD for match score | `routers/job.py` |
| FR-14 | User can generate a 5-question AI mock interview | `routers/interview.py` |
| FR-15 | User can evaluate individual interview answers | `routers/interview.py` |
| FR-16 | User can complete an interview session for final score | `routers/interview.py` |
| FR-17 | User can generate a personalized 4-week learning roadmap | `routers/roadmap.py` |
| FR-18 | User can update roadmap progress (0-100%) | `routers/roadmap.py` |
| FR-19 | User can send messages to AI Career Copilot | `routers/chat.py` |
| FR-20 | User can clear chat history | `routers/chat.py` |
| FR-21 | Dashboard returns aggregated metrics | `routers/dashboard.py` |
| FR-22 | Analytics returns weighted placement readiness score | `routers/analytics.py` |
| FR-23 | User can update their profile fields | `routers/auth.py` |
| FR-24 | Logout clears local token and redirects to /login | `store/authStore.ts` |

---

## 6. Non-Functional Requirements

| NFR-ID | Requirement | Category |
|---|---|---|
| NFR-01 | API responses should return within 10 seconds for non-AI endpoints | Performance |
| NFR-02 | JWT tokens must be validated on every protected request | Security |
| NFR-03 | Passwords must be stored as bcrypt hashes (never plaintext) | Security |
| NFR-04 | Security headers must be present on all HTTP responses | Security |
| NFR-05 | CORS must restrict cross-origin access to whitelisted origins | Security |
| NFR-06 | Resume upload must reject files > 5 MB | Reliability |
| NFR-07 | Resume upload must reject non-PDF files | Reliability |
| NFR-08 | Invalid UUIDs in path parameters must return 422 or 404 | Reliability |
| NFR-09 | Expired JWT tokens must be rejected with 401 | Security |
| NFR-10 | User data must be isolated (users cannot access other users' records) | Security |

---

## 7. Testing Environment

### Local Test Environment

| Component | Configuration |
|---|---|
| **Backend URL** | `http://localhost:8000` |
| **Frontend URL** | `http://localhost:5173` |
| **Database** | SQLite (`backend/careerpilot.db`) — dev default |
| **Python** | 3.13 (from `.python-version`) |
| **Node.js** | LTS (for frontend) |
| **Browser** | Google Chrome (latest) |
| **OS** | Windows |
| **Test Runner (API)** | pytest |
| **Test Runner (UI)** | pytest + Selenium WebDriver |

### Test Data

| Data Type | Description |
|---|---|
| Test Account 1 | `testuser1@careerpilot.test` / `TestPass123` |
| Test Account 2 | `testuser2@careerpilot.test` / `TestPass456` |
| Dummy PDF | `test_resume.pdf` — valid PDF file |
| Dummy non-PDF | `test_resume.txt` — text file for rejection testing |
| Test JD Text | 50+ character software engineering job description |

### Environment Variables for Testing

```
TEST_BASE_URL=http://localhost:8000
TEST_EMAIL=testuser1@careerpilot.test
TEST_PASSWORD=TestPass123
TEST_FRONTEND_URL=http://localhost:5173
```

---

## 8. Testing Tools

| Tool | Version | Purpose |
|---|---|---|
| pytest | ≥7.0 | API test runner |
| requests | ≥2.31 | HTTP API calls in tests |
| Selenium WebDriver | ≥4.0 | UI automation |
| pytest-html | ≥4.0 | HTML test reports |
| python-dotenv | ≥1.0 | Load .env in test scripts |
| openpyxl | ≥3.1 | Generate Excel test reports |
| webdriver-manager | ≥4.0 | Auto-manage ChromeDriver |
| Postman / Swagger UI | — | Manual API exploration |
| Chrome DevTools | — | Network inspection |

---

## 9. Testing Methodology

1. **Black-box testing** — Test against API contracts and UI behavior without modifying source code.
2. **Equivalence Partitioning** — Partition valid/invalid inputs into equivalence classes.
3. **Boundary Value Analysis** — Test at and around boundary values.
4. **Decision Table Testing** — Map input combinations to expected outcomes.
5. **State Transition Testing** — Test auth state, interview session states, roadmap statuses.
6. **Exploratory Testing** — Unscripted discovery of unexpected behavior.
7. **Regression Testing** — Automated suite to run after any change.

---

## 10. Entry Criteria

- [ ] Backend application starts without errors (`uvicorn main:app`)
- [ ] Frontend application starts without errors (`npm run dev`)
- [ ] `/health` endpoint returns `{"status": "healthy"}`
- [ ] Database (SQLite) is accessible and tables are created
- [ ] Test environment variables are configured
- [ ] At least one dummy PDF file is available for upload testing
- [ ] Test accounts do not exist yet (clean DB) OR are known to already exist

---

## 11. Exit Criteria

- [ ] All 35+ test cases have been executed or marked BLOCKED with reason
- [ ] All defects are documented in `04_Defect_Reports/`
- [ ] All automation scripts are saved and runnable
- [ ] Final test report is generated with pass/fail/blocked counts
- [ ] No Critical or High severity defects are marked as open without documentation
- [ ] All files are committed to `software-testing-portfolio` branch

---

## 12. Risks and Limitations

| Risk ID | Risk | Impact | Mitigation |
|---|---|---|---|
| R-01 | AI endpoints require live OpenRouter API key | High — AI tests cannot run without key | Mark as BLOCKED if key unavailable; test with mock where possible |
| R-02 | No server-side logout invalidation | Medium — security gap | Document as defect DEF-001 |
| R-03 | Frontend/backend password validation divergence | Low | Document and test both paths |
| R-04 | No rate limiting on auth endpoints | Medium | Document as security observation |
| R-05 | SQLite WAL mode may cause concurrency issues | Low | Use sequential test execution |
| R-06 | Dynamic ALTER TABLE migration in `main.py` | Low | Document as code quality observation |
| R-07 | Test data persistence between runs | Medium | Use unique emails per run (timestamp-based) |
| R-08 | ChromeDriver version mismatch | Low | Use `webdriver-manager` for auto-resolution |

---

## 13. Test Deliverables

| Deliverable | Location |
|---|---|
| Project Analysis | `PROJECT_ANALYSIS.md` |
| Test Plan (this doc) | `01_Test_Plan/Test_Plan.md` |
| Testing Strategy | `01_Test_Plan/Testing_Strategy.md` |
| Scope & Objectives | `01_Test_Plan/Scope_and_Objectives.md` |
| Functional Test Cases | `02_Test_Case_Design/Functional_Test_Cases.md` |
| Equivalence Partitioning | `02_Test_Case_Design/Equivalence_Partitioning.md` |
| Boundary Value Analysis | `02_Test_Case_Design/Boundary_Value_Analysis.md` |
| Decision Table Testing | `02_Test_Case_Design/Decision_Table_Testing.md` |
| State Transition Testing | `02_Test_Case_Design/State_Transition_Testing.md` |
| Execution Report | `03_Test_Execution/Execution_Summary.md` |
| Defect Reports | `04_Defect_Reports/Defect_Summary.md` |
| Selenium Automation | `05_Test_Automation/selenium/` |
| API Automation | `05_Test_Automation/api_tests/` |
| Final Report | `06_Test_Reports/Final_Test_Report.md` |
| Coverage Report | `06_Test_Reports/Coverage_Report.md` |
| Conclusion | `Conclusion.md` |
| Portfolio README | `README.md` |

---

*Document end — Test Plan v1.0*
