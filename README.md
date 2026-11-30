<div align="center">

# 🚀 CareerPilot AI — Software Testing & Automation Portfolio

**A complete academic software testing portfolio for the CareerPilot AI placement readiness platform**

![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python)
![pytest](https://img.shields.io/badge/pytest-7.4+-green?logo=pytest)
![Selenium](https://img.shields.io/badge/Selenium-4.15+-orange?logo=selenium)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115-teal?logo=fastapi)
![React](https://img.shields.io/badge/React-19-blue?logo=react)

</div>

---

## 📋 Project Overview

This repository contains a complete Software Testing and Automation portfolio for **CareerPilot AI** — an AI-powered placement readiness platform that helps engineering students prepare for job placements through resume analysis, company matching, mock interviews, learning roadmaps, and career analytics.

The testing portfolio was created by systematically inspecting the existing application source code and designing a comprehensive testing strategy **without modifying the production application**.

---

## 🎯 Objectives

| Objective | Outcome |
|---|---|
| Analyze complete application architecture | ✅ PROJECT_ANALYSIS.md — 642 lines |
| Design comprehensive test cases | ✅ 40 test cases across 10 modules |
| Apply 4 formal testing techniques | ✅ EP, BVA, Decision Table, State Transition |
| Implement API automation | ✅ 51+ pytest tests across 7 modules |
| Implement UI automation | ✅ 10+ Selenium tests with Page Object Model |
| Identify real defects | ✅ 4 defects from static source analysis |
| Generate professional reports | ✅ Final report, coverage report, defect report |

---

## 🏗️ Application Architecture

```
CareerPilot AI
├── Backend: FastAPI 0.115 / Python 3.13 / SQLAlchemy async
│   ├── Auth: JWT HS256 (python-jose + bcrypt)
│   ├── AI: OpenRouter API (google/gemma-4-26b-a4b-it:free)
│   ├── DB: SQLite (dev) / PostgreSQL 16 (prod)
│   └── 28 REST API endpoints across 8 routers
└── Frontend: React 19 / TypeScript / Vite 8 / Tailwind CSS
    ├── State: Zustand (localStorage persisted)
    ├── Data: TanStack Query v5
    ├── Forms: React Hook Form + Zod
    └── 10 protected pages + auth routes
```

---

## 📦 Modules Tested

| # | Module | Routes | Endpoints | Test Cases |
|---|---|---|---|---|
| 1 | User Authentication | /login, /register | 4 | 13 |
| 2 | Dashboard | /dashboard | 1 | 2 |
| 3 | Resume Analyzer | /resume | 7 | 8 |
| 4 | Company Match | /company-match | 6 | 5 |
| 5 | Mock Interview | /interview | 7 | 3 |
| 6 | Learning Roadmap | /roadmap | 5 | 3 |
| 7 | AI Career Copilot | /chat | 4 | 4 |
| 8 | Analytics | /analytics | 1 | 1 |
| 9 | User Profile | /profile | 1 | 1 |
| 10 | Security/Headers | — | — | 1 |

---

## 🧪 Testing Techniques

### A. Equivalence Partitioning
Divided inputs into valid/invalid classes. Applied to email, password, file type, JD text, UUID parameters, auth tokens, and all string length fields.

### B. Boundary Value Analysis
Tested at boundary edges for 9 field sets:
- Password: 7 (❌), **8** (✅), 9 (✅)
- Full name: 1 (❌), **2** (✅), 254 (✅), **255** (✅), 256 (❌)
- Graduation year: 2019 (❌), **2020** (✅), **2035** (✅), 2036 (❌)
- JD text: 19 (❌), **20** (✅)
- Chat message: 0 (❌), **1** (✅), **4000** (✅), 4001 (❌)
- Roadmap progress: -1 (❌), **0** (✅), **100** (✅), 101 (❌)

### C. Decision Table Testing
7 decision tables mapping condition combinations to actions:
- Login (4 rules), Registration (5 rules), Resume Upload (5 rules), Match Analyze (5 rules), Auth Access (4 rules), Interview Generate (4 rules), Roadmap Progress (5 rules)

### D. State Transition Testing
4 state machines modelled and tested:
- Authentication: Unauthenticated → Authenticated → Session Expired
- Interview Session: pending → in_progress → completed
- Resume Active Status: none → active → multi-resume → deleted
- Roadmap Status: active → completed → archived

---

## 🛠️ Tools Used

| Tool | Purpose | Version |
|---|---|---|
| pytest | API test runner | ≥7.4.0 |
| requests | HTTP API calls | ≥2.31.0 |
| Selenium WebDriver | UI automation | ≥4.15.0 |
| webdriver-manager | ChromeDriver management | ≥4.0.1 |
| pytest-html | HTML test reports | ≥4.1.0 |
| python-dotenv | Environment variable loading | ≥1.0.1 |
| openpyxl | Excel report generation | ≥3.1.2 |

---

## ⚡ Quick Start — Run the Test Suite

### Prerequisites
- Python 3.8+
- Google Chrome browser
- CareerPilot AI backend running on `http://localhost:8000`
- CareerPilot AI frontend running on `http://localhost:5173` (for UI tests)

### Setup

```bash
# 1. Navigate to automation directory
cd "Software-Testing-Portfolio/05_Test_Automation"

# 2. Install dependencies
pip install -r requirements.txt

# 3. Configure test environment
copy .env.test.example .env.test
# Edit .env.test with your local credentials

# 4. Run all API tests
pytest api_tests/ -v --html=selenium/reports/api_test_report.html

# 5. Run all UI tests
pytest selenium/tests/ -v --html=selenium/reports/ui_test_report.html

# 6. Open report
start selenium/reports/api_test_report.html
```

### Environment Variables (.env.test)

```env
TEST_BASE_URL=http://localhost:8000
TEST_FRONTEND_URL=http://localhost:5173
TEST_EMAIL=testuser1@careerpilot.test
TEST_PASSWORD=TestPass123!
CHROME_HEADLESS=true
```

---

## 📊 Test Results (Observed — 2026-11-29)

| Metric | Count |
|---|---|
| Total Test Cases Designed | 40 (29 Passed, 0 Failed, 9 Blocked, 2 Not Executed) |
| API Tests Automated & Executed | 82 collected (**75 Passed, 7 Skipped, 0 Failed**) |
| UI Tests Automated | 19 collected across 6 modules (POM) |
| Defects Found | 5 (DEF-001 to DEF-005) |
| Security Findings | 4 |
| API Endpoint Coverage | 86% (31/36) |
| Validation Rule Coverage | 100% (13/13) |

---

## 📁 Repository Structure

```
Software-Testing-Portfolio/
├── README.md                          ← This file
├── PROJECT_ANALYSIS.md                ← Architecture discovery (642 lines)
│
├── 01_Test_Plan/
│   ├── Test_Plan.md                   ← Full test plan (12 sections)
│   ├── Testing_Strategy.md            ← Methodology and framework
│   └── Scope_and_Objectives.md        ← Scope and constraints
│
├── 02_Test_Case_Design/
│   ├── Functional_Test_Cases.md       ← 40 detailed test cases
│   ├── Equivalence_Partitioning.md    ← 12 EP sets across all modules
│   ├── Boundary_Value_Analysis.md     ← 9 BVA sets (40+ boundary cases)
│   ├── Decision_Table_Testing.md      ← 7 decision tables
│   └── State_Transition_Testing.md    ← 4 state machines
│
├── 03_Test_Execution/
│   └── Execution_Summary.md           ← Execution plan + status table
│
├── 04_Defect_Reports/
│   └── Defect_Summary.md              ← 4 defects with evidence
│
├── 05_Test_Automation/
│   ├── requirements.txt               ← pip dependencies
│   ├── .env.test.example              ← Environment template
│   ├── api_tests/
│   │   ├── conftest.py                ← Shared fixtures
│   │   ├── test_auth.py               ← 15 auth tests
│   │   ├── test_resume.py             ← 8 resume tests
│   │   ├── test_job.py                ← 8 job/match tests
│   │   ├── test_interview.py          ← 7 interview tests
│   │   ├── test_roadmap.py            ← 7 roadmap tests
│   │   ├── test_chat.py               ← 7 chat tests
│   │   └── test_analytics.py          ← 5 analytics + security tests
│   └── selenium/
│       ├── conftest.py                ← Driver setup + screenshot-on-fail
│       ├── config.py                  ← Test configuration
│       ├── pages/
│       │   ├── base_page.py           ← BasePage POM
│       │   ├── login_page.py          ← LoginPage POM
│       │   ├── register_page.py       ← RegisterPage POM
│       │   └── dashboard_page.py      ← DashboardPage POM
│       ├── tests/
│       │   ├── test_auth_ui.py        ← 5 auth UI tests
│       │   └── test_dashboard_ui.py   ← 5 navigation tests
│       └── reports/                   ← HTML reports (auto-generated)
│
├── 06_Test_Reports/
│   ├── Final_Test_Report.md           ← Executive test report
│   └── Coverage_Report.md             ← Endpoint + rule coverage
│
├── 07_Screenshots/                    ← Failure screenshots (auto-saved)
│
└── Conclusion.md                      ← Summary and recommendations
```

---

## 🔍 Key Defects Found

| ID | Severity | Finding |
|---|---|---|
| DEF-001 | Medium | JWT tokens remain valid after client logout (no server invalidation) |
| DEF-002 | Low | Backend password complexity weaker than frontend validation |
| DEF-003 | Medium | No rate limiting on authentication endpoints |
| DEF-004 | Low | Schema migrations in app startup code instead of Alembic |
| DEF-005 | Medium | User Profile page is read-only despite backend PUT /profile API |

---

## 👥 Team Information

| Role | Name | Contact |
|---|---|---|
| Student 1 | **Chandan S T** | USN: 1MS23IS030 |
| Student 2 | **M P Pavan Kumar** | USN: 1MS23IS059 |
| Project Guide | **Mrs. Kavya K S** | Assistant Professor, Dept. of ISE |
| Institution | **Ramaiah Institute of Technology** | Bengaluru, Karnataka 560054 |
| Subject & Year | **Software Testing** | **2026–2027** |

---

## 📌 Important Notes

- ⚠️ **Never commit `.env.test`** — it contains credentials. Only `.env.test.example` is committed.
- ⚠️ **Never run tests against production data** — always use dedicated test accounts.
- ✅ AI-dependent tests auto-skip gracefully when `OPENROUTER_API_KEY` is not set.
- ✅ All test accounts use timestamps in emails to avoid conflicts between runs.
- ✅ No existing application source files were modified in creating this portfolio.

---

<div align="center">

**Made for academic purposes · CareerPilot AI Testing Portfolio · 2026**

</div>


