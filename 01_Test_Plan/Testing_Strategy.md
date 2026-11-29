# Testing Strategy
## CareerPilot AI — Software Testing & Automation Project

**Document ID:** TS-CPAI-001  
**Version:** 1.0  
**Date:** 2026-11-29  

---

## 1. Overview

This document defines the testing strategy applied to the CareerPilot AI platform. The strategy is designed around the actual application architecture discovered during Phase 1 analysis.

---

## 2. Testing Levels

### 2.1 API-Level Testing (Primary)

**Tool:** pytest + requests  
**Target:** All 28 backend API endpoints  
**Location:** `05_Test_Automation/api_tests/`

Since the application has zero existing test coverage, API testing is the most impactful starting point. It allows testing of all business logic without browser overhead.

**Coverage targets:**
- Authentication endpoints (register, login, me, profile)
- Resume management endpoints (upload, list, get, rename, set-active, delete)
- Job description + match endpoints (parse, list, get, delete, analyze, history)
- Interview endpoints (generate, feedback, evaluate, complete, list, get, delete)
- Roadmap endpoints (generate, list, get, progress update, delete)
- Chat endpoints (send, history, context, clear)
- Analytics and Dashboard endpoints

### 2.2 UI Automation Testing (Secondary)

**Tool:** Selenium WebDriver 4 + Python  
**Target:** Critical user journeys in the React frontend  
**Pattern:** Page Object Model (POM)  
**Location:** `05_Test_Automation/selenium/`

**Coverage targets:**
- Login / Register flow
- Dashboard loading verification
- Navigation between modules
- Resume upload form validation
- Company match form interaction
- Interview configuration flow
- Profile update
- Logout

### 2.3 Manual Testing (Documentation + Edge Cases)

**Location:** `03_Test_Execution/`  
**Scope:** Test cases that require visual inspection or AI-dependent behavior

---

## 3. Testing Techniques Applied

### A. Equivalence Partitioning (EP)

Divide input domains into classes where all values in a class behave the same way.

**Applied to:**
- Email field: valid emails / invalid emails / empty
- Password: ≥8 chars (valid) / <8 chars (invalid) / empty
- Graduation year: 2020-2035 (valid) / <2020 / >2035 / non-integer
- Resume file: PDF (valid) / non-PDF (invalid) / >5MB (invalid)
- JD raw_text: ≥20 chars (valid) / <20 chars (invalid) / empty
- Chat message: 1-4000 chars (valid) / >4000 chars / empty
- Match score output: 0-100 (always integers from AI)

### B. Boundary Value Analysis (BVA)

Test at the boundary edges of valid ranges.

**Applied to:**
- Password length: 7 chars (invalid), 8 chars (valid min), 9 chars (valid)
- Full name: 1 char (invalid), 2 chars (valid min), 255 chars (valid max), 256 chars (invalid)
- Graduation year: 2019 (invalid), 2020 (valid min), 2035 (valid max), 2036 (invalid)
- JD raw_text: 19 chars (invalid), 20 chars (valid min)
- Roadmap progress: -1 (invalid), 0 (valid min), 100 (valid max), 101 (invalid)
- Chat message: 0 chars (invalid), 1 char (valid min), 4000 chars (valid max), 4001 chars (invalid)
- Display_name rename: 0 chars (invalid), 1 char (valid min), 255 chars (valid max)

### C. Decision Table Testing

Map combinations of conditions to expected system actions.

**Applied to:**
- Login: email valid/invalid × password valid/invalid → 4 combinations
- Register: email unique/duplicate × password valid/invalid × name valid/invalid
- Resume upload: file type × file size combinations
- Match analyze: resume_id present/absent × jd_id present/absent × raw_jd_text present/absent

### D. State Transition Testing

Model system states and test transitions between them.

**Applied to:**
- Authentication states: Unauthenticated → Authenticated → Logged Out
- Interview session states: pending → in_progress → completed
- Roadmap status states: active → completed → archived
- Resume active state: inactive → active (only one active at a time)

---

## 4. Test Data Strategy

### 4.1 Reusable Test Data

```python
# Valid test data
VALID_EMAIL = "testuser_<timestamp>@careerpilot.test"
VALID_PASSWORD = "TestPass123!"
VALID_FULL_NAME = "Test User"
VALID_COLLEGE = "Test Institute of Technology"
VALID_BRANCH = "Computer Science"
VALID_GRAD_YEAR = 2025

# Invalid test data
INVALID_EMAIL_NO_AT = "notanemail"
INVALID_EMAIL_NO_DOMAIN = "user@"
SHORT_PASSWORD = "abc123"       # 7 chars — below min
EMPTY_STRING = ""
VERY_LONG_STRING = "A" * 300   # Exceeds max lengths
INVALID_GRAD_YEAR_LOW = 2019
INVALID_GRAD_YEAR_HIGH = 2036
INVALID_UUID = "not-a-valid-uuid"
```

### 4.2 Test File Assets

| File | Purpose |
|---|---|
| `05_Test_Automation/test_data/test_resume.pdf` | Valid PDF for upload testing |
| `05_Test_Automation/test_data/test_resume.txt` | Non-PDF for rejection testing |
| `05_Test_Automation/test_data/large_file.pdf` | >5MB PDF for size rejection |
| `05_Test_Automation/test_data/sample_jd.txt` | Sample job description text |

### 4.3 Test Account Isolation

- Each test run creates accounts with timestamp-based emails to avoid conflicts.
- Test accounts are created fresh at the start of each API test session.
- Selenium tests use dedicated, pre-registered accounts stored in `.env.test`.

---

## 5. Automation Framework Architecture

### API Tests — pytest structure

```
05_Test_Automation/api_tests/
├── conftest.py          # Fixtures: base_url, auth_headers, test_user
├── test_auth.py         # Authentication endpoint tests
├── test_resume.py       # Resume management tests
├── test_job.py          # Job description + matching tests
├── test_interview.py    # Interview session tests
├── test_roadmap.py      # Roadmap tests
├── test_chat.py         # Chat copilot tests
├── test_analytics.py    # Analytics + dashboard tests
└── test_security.py     # Auth bypass + header tests
```

### Selenium Tests — POM structure

```
05_Test_Automation/selenium/
├── conftest.py          # Driver setup/teardown, screenshot on fail
├── config.py            # Load .env.test settings
├── pages/
│   ├── base_page.py     # BasePage with common wait methods
│   ├── login_page.py    # LoginPage POM
│   ├── register_page.py # RegisterPage POM
│   ├── dashboard_page.py
│   ├── resume_page.py
│   ├── job_match_page.py
│   ├── interview_page.py
│   └── profile_page.py
└── tests/
    ├── test_auth_ui.py
    ├── test_dashboard_ui.py
    ├── test_resume_ui.py
    ├── test_navigation_ui.py
    └── test_profile_ui.py
```

---

## 6. Defect Classification

### Severity Levels

| Level | Definition | Examples |
|---|---|---|
| **Critical** | System unusable, data loss, security breach | Auth bypass, data corruption |
| **High** | Major feature broken, no workaround | Resume upload fails entirely |
| **Medium** | Feature partially works, workaround exists | Validation message missing |
| **Low** | Minor UI issue, cosmetic, minor UX flaw | Label typo, alignment issue |

### Priority Levels

| Level | Definition |
|---|---|
| **P1** | Must fix before release |
| **P2** | Fix in next sprint |
| **P3** | Fix when time allows |
| **P4** | Backlog / nice to have |

---

## 7. Reporting

- **API Test Reports:** HTML generated by `pytest-html` → `05_Test_Automation/selenium/reports/`
- **Execution Summary:** Markdown table in `03_Test_Execution/Execution_Summary.md`
- **Defect Report:** `04_Defect_Reports/Defect_Summary.md`
- **Final Report:** `06_Test_Reports/Final_Test_Report.md`
- Screenshots captured on Selenium test failures → `07_Screenshots/`

---

*Document end — Testing Strategy v1.0*
