<div align="center">

# RAMAIAH INSTITUTE OF TECHNOLOGY
### Department of Information Science and Engineering
MSRIT Post, M S Ramaiah Nagar, MSR Nagar, Bengaluru, Karnataka 560054  
**Academic Year: 2026–2027**

---

## Course: Software Testing

# CareerPilot AI – AI-Powered Placement Readiness Platform
### Software Testing & Automation Project Report

**Submitted by:**

| Name | USN |
|---|---|
| **Chandan S T** | `1MS23IS059` |
| **M P Pavan Kumar** | `1MS23IS059` |

**Under the Guidance of:**  
**Mrs. Kavya K S**  
Assistant Professor  
Department of Information Science and Engineering  

</div>

---

## 1. Problem Statement

Modern placement preparation platforms integrate multiple AI-driven workflows—resume parsing, ATS scoring, job description matching, mock interviews, and personalized roadmaps—across decoupled frontend and backend services. Without systematic quality assurance, such applications suffer from broken input validation, authorization leaks, inconsistent state transitions, and silent frontend-backend contract mismatches.

Prior to this project, **CareerPilot AI** had **zero automated test coverage** and no formal test documentation. The objective of this project is to inspect, test, automate, document, and report on the existing full-stack **CareerPilot AI** application without altering production business logic or deployment configurations, ensuring functional correctness, security compliance, and academic reproducibility.

---

## 2. Application Modules Under Test

CareerPilot AI is built with **FastAPI (Python 3.13)**, **SQLAlchemy 2.0 (Async)**, **JWT (HS256)**, and **React 19 + TypeScript + Vite**. Ten modules and 36 API routes (28 core endpoints across 8 routers) were inspected and mapped:

| # | Module | Frontend Route | Backend Prefix | Key Functionalities Tested |
|---|---|---|---|---|
| 1 | **User Authentication** | `/login`, `/register` | `/api/v1/auth` | Registration, login, JWT issuance, `/auth/me`, duplicate email conflict (`409`) |
| 2 | **Dashboard** | `/dashboard` | `/api/v1/dashboard` | Aggregated placement metrics, recent activity feed, auth guard |
| 3 | **Resume Analyzer** | `/resume` | `/api/v1/resume` | PDF upload validation, multi-resume listing, rename, set-active, delete, ATS score |
| 4 | **Company Match** | `/company-match` | `/api/v1/jd`, `/api/v1/match` | Job title/company/JD input validation, JD parsing, resume–JD matching, skill gaps |
| 5 | **Mock Interview** | `/interview` | `/api/v1/interview` | Role & company selection, custom role/company toggles, session creation, evaluation |
| 6 | **Learning Roadmap** | `/roadmap` | `/api/v1/roadmap` | 4-week roadmap generation, progress tracking (`0–100%`), status transitions |
| 7 | **AI Career Copilot** | `/chat` | `/api/v1/chat` | Prompt submission (`1–4000` chars), chat history retrieval & clearing, context summary |
| 8 | **Analytics** | `/analytics` | `/api/v1/analytics` | Weighted placement readiness summary and skill matrix |
| 9 | **User Profile** | `/profile` | `/api/v1/auth/profile` | Academic details display (`College`, `Branch`, `Graduation Year`) and API update |
| 10 | **Logout & Security** | Navigation bar | Middleware | Client-side token clearing, route guards, security headers (`X-Frame-Options`, etc.) |

---

## 3. Testing Methodology and Test Case Design

The project followed the major stages of the **Software Testing Life Cycle (STLC)**, described below.

### 3.1 Requirement and Application Understanding
- Conducted full static inspection of `backend/` (8 routers, 7 ORM models, 8 Pydantic schemas, 9 services, `auth_middleware.py`) and `frontend/` (10 React pages, Zustand `authStore.ts`, Zod schemas in `auth.ts`, `apiError.ts`).
- Documented all 28+ endpoints, 8-step JWT validation pipeline, database constraints, and input rules in [`PROJECT_ANALYSIS.md`](../PROJECT_ANALYSIS.md) (642 lines).

### 3.2 Test Planning
- Prepared [`01_Test_Plan/Test_Plan.md`](../01_Test_Plan/Test_Plan.md), [`Testing_Strategy.md`](../01_Test_Plan/Testing_Strategy.md), and [`Scope_and_Objectives.md`](../01_Test_Plan/Scope_and_Objectives.md).
- Defined entry/exit criteria, isolated local test environment (`127.0.0.1:8009` + dedicated `test_careerpilot.db`), safety rules (never touching production Render deployment or real user data), and risk mitigations for OpenRouter AI dependencies.

### 3.3 Test Case Design
- Designed **40 detailed functional test cases** (`TC-001` to `TC-040`) in [`02_Test_Case_Design/Functional_Test_Cases.xlsx`](../02_Test_Case_Design/Functional_Test_Cases.xlsx) and [`.md`](../02_Test_Case_Design/Functional_Test_Cases.md) covering all 10 modules (24 Priority-1, 16 Priority-2).
- Each test case includes: Test Case ID, Module, Test Scenario, Preconditions, Test Steps, Test Data, Expected Result, Actual Result, Status, Priority, and Technique.

### 3.4 Testing Techniques Used

| Technique | Deliverable | Application in CareerPilot AI |
|---|---|---|
| **Equivalence Partitioning (EP)** | [`Equivalence_Partitioning.md`](../02_Test_Case_Design/Equivalence_Partitioning.md) | 12 partition sets: email formats, password lengths, graduation years, PDF vs. non-PDF uploads, JD length, chat length, UUID format, Bearer tokens |
| **Boundary Value Analysis (BVA)** | [`Boundary_Value_Analysis.md`](../02_Test_Case_Design/Boundary_Value_Analysis.md) | 9 boundary sets: password (`7`, `8`), full name (`1`, `2`, `255`, `256`), graduation year (`2019`, `2020`, `2035`, `2036`), JD `raw_text` (`19`, `20`), chat (`0`, `1`, `4000`, `4001`), roadmap progress (`-1`, `0`, `100`, `101`), display name (`0`, `1`, `255`, `256`), role (`1`, `2`, `255`, `256`) |
| **Decision Table Testing (DT)** | [`Decision_Table_Testing.md`](../02_Test_Case_Design/Decision_Table_Testing.md) | 7 decision tables: Login (4 rules), Registration (5 rules), Resume Upload (5 rules), Job Match (5 rules), Protected Access (4 rules), Interview Generation (4 rules), Roadmap Progress (5 rules) |
| **State Transition Testing (ST)** | [`State_Transition_Testing.md`](../02_Test_Case_Design/State_Transition_Testing.md) | 4 state machines: Authentication (`Unauthenticated → Authenticated → Expired`), Interview Session (`pending → in_progress → completed`), Resume Active Flag, Roadmap Status (`active → completed → archived`) |

---

## 4. Test Automation

### 4.1 Automation Tools and Technologies

| Tool / Library | Purpose |
|---|---|
| **Python 3.13 & pytest 9.2.0** | Automated API & UI test runner |
| **requests 2.34.2** | REST API request execution and schema validation |
| **pytest-html 4.2.0** | Self-contained HTML test execution report generation |
| **Selenium WebDriver 4.54.0** | Browser UI automation using Page Object Model (POM) |
| **python-dotenv 1.2.4** | Environment-based configuration (`.env.test.example`) |
| **openpyxl 3.1.5** | Automated Excel test case, execution, and defect workbooks |

### 4.2 Automation Execution
- **API Automation (`05_Test_Automation/api_tests/`):** Implemented **82 automated API tests** across 7 modules (`test_auth.py`, `test_resume.py`, `test_job.py`, `test_interview.py`, `test_roadmap.py`, `test_chat.py`, `test_analytics.py`) with isolated session fixtures in `conftest.py`.
- **UI Automation (`05_Test_Automation/selenium/`):** Implemented **Page Object Model** with 8 page classes (`BasePage`, `LoginPage`, `RegisterPage`, `DashboardPage`, `ResumePage`, `JobMatchPage`, `InterviewPage`, `ProfilePage`) and **19 UI tests** across 6 test files using explicit waits and automatic failure screenshots.

---

## 5. Test Execution Results and Analysis

### 5.1 Automated API Suite Execution (Observed)
Executed against an isolated local FastAPI instance (`http://127.0.0.1:8009`) with a clean SQLite test database and `OPENROUTER_API_KEY=""` (so no external AI credits were consumed):

| Metric | Count | Percentage |
|---|---|---|
| **Total Collected** | 82 | 100.0% |
| **Passed** | **75** | **91.5%** |
| **Skipped** *(AI key unset)* | **7** | **8.5%** |
| **Failed / Errors** | **0** | **0.0%** |
| **Execution Time** | 16.72s | — |

HTML Report: [`05_Test_Automation/selenium/reports/api_test_report.html`](../05_Test_Automation/selenium/reports/api_test_report.html)

### 5.2 Functional Test Cases Summary (`TC-001` – `TC-040`)

| Status | Count | Percentage |
|---|---|---|
| ✅ **PASSED** | 29 | 72.5% |
| ❌ **FAILED** | 0 | 0.0% |
| 🚫 **BLOCKED** *(requires `OPENROUTER_API_KEY`)* | 9 | 22.5% |
| ⬜ **NOT EXECUTED** *(depends on uploaded resume)* | 2 | 5.0% |
| **TOTAL** | **40** | **100.0%** |

> During execution, an insightful real-world finding occurred: `pydantic` `EmailStr` (`email-validator`) rejected `.test` domains (`@careerpilot.test`) as IANA-reserved special-use domains (`HTTP 422`), confirming strict RFC email validation. Switching test fixtures to `@example.com` resolved all 47 setup errors immediately.

### 5.3 Application Screenshots (Live Local Execution)

| Login Page (`/login`) | Dashboard Page (`/dashboard`) |
|---|---|
| ![Login Page](../07_Screenshots/01_Login_Page.png) | ![Dashboard Page](../07_Screenshots/02_Dashboard_Page.png) |

| Resume Analyzer (`/resume`) | Company Match (`/company-match`) |
|---|---|
| ![Resume Analyzer](../07_Screenshots/03_Resume_Analyzer_Page.png) | ![Company Match](../07_Screenshots/04_Company_Match_Page.png) |

| Mock Interview (`/interview`) | User Profile (`/profile` — DEF-005) |
|---|---|
| ![Mock Interview](../07_Screenshots/05_Mock_Interview_Page.png) | ![User Profile](../07_Screenshots/06_Profile_Page_ReadOnly_DEF005.png) |

| FastAPI Swagger UI (`/docs`) |
|---|
| ![Swagger API Docs](../07_Screenshots/07_Swagger_API_Docs.png) |

---

## 6. Defect Identification and Reporting

Five real defects were identified through static source inspection and live UI verification (recorded in [`04_Defect_Reports/Defect_Report.xlsx`](../04_Defect_Reports/Defect_Report.xlsx) and [`Defect_Summary.md`](../04_Defect_Reports/Defect_Summary.md)):

| Defect ID | Title | Module | Severity | Priority | Status |
|---|---|---|---|---|---|
| **DEF-001** | JWT tokens remain valid after client-side logout (no server-side revocation) | Authentication / Logout | Medium | P2 | Open |
| **DEF-002** | Backend accepts passwords without uppercase or digit (frontend Zod vs. backend Pydantic gap) | Authentication / Register | Low | P3 | Open |
| **DEF-003** | No rate limiting on `/api/v1/auth/login` and `/auth/register` | Authentication | Medium | P2 | Open |
| **DEF-004** | Inline `ALTER TABLE` SQL in `backend/main.py` startup instead of Alembic | Backend Core | Low | P3 | Open |
| **DEF-005** | User Profile page (`/profile`) is read-only despite `PUT /api/v1/auth/profile` and `useUpdateProfile` existing | User Profile | Medium | P2 | Open |

---

## 7. Project Deliverables and GitHub Repository

- **GitHub Repository:** https://github.com/MPPavanKumar/software-testing  
- **Branch:** `software-testing-portfolio`  
- **Key Deliverables:**
  - `01_Test_Plan/` — `Test_Plan.md`, `Testing_Strategy.md`, `Scope_and_Objectives.md`
  - `02_Test_Case_Design/` — `Functional_Test_Cases.xlsx`, `Functional_Test_Cases.md`, `Equivalence_Partitioning.md`, `Boundary_Value_Analysis.md`, `Decision_Table_Testing.md`, `State_Transition_Testing.md`
  - `03_Test_Execution/` — `Test_Execution_Report.xlsx`, `Execution_Summary.md`
  - `04_Defect_Reports/` — `Defect_Report.xlsx`, `Defect_Summary.md`
  - `05_Test_Automation/` — `api_tests/` (82 tests), `selenium/` (8 POM pages, 19 tests), `api_test_report.html`
  - `06_Test_Reports/` — `Final_Test_Report.md`, `Coverage_Report.md`, `Project_Report.md`
  - `07_Screenshots/` — 7 live application screenshots

---

## 8. Conclusion and Results

This project transformed **CareerPilot AI** from a zero-test-coverage repository into a structured, reproducible **Software Testing & Automation Portfolio**. All 10 application modules were analyzed, **40 functional test cases** were designed using EP, BVA, Decision Tables, and State Transition techniques, and **82 automated API tests** plus **19 Selenium POM UI tests** were implemented.

- **API Verification:** 75/75 non-AI tests passed (`0` failures) in `16.72s`, confirming JWT enforcement, input boundaries, security headers, and user data isolation.
- **Defect Discovery:** 5 genuine architectural/security/UI defects (`DEF-001` to `DEF-005`) were documented with source evidence and live screenshots.
- **Production Safety:** All testing was performed in an isolated local environment with zero impact on production deployment or user data.
