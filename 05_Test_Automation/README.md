# Test Automation — Setup & Execution Guide

## Overview

This directory contains two suites of automated tests for CareerPilot AI:
- **`api_tests/`** — pytest + requests (API layer)
- **`selenium/`** — Selenium WebDriver with POM (UI layer)

---

## Prerequisites

| Requirement | Purpose |
|---|---|
| Python 3.8+ | Running test scripts |
| Google Chrome | Selenium UI tests |
| Backend running on port 8000 | API tests + UI tests |
| Frontend running on port 5173 | UI tests only |

---

## Installation

```bash
# From this directory
pip install -r requirements.txt
```

---

## Configuration

```bash
copy .env.test.example .env.test
```

Edit `.env.test`:
```ini
TEST_BASE_URL=http://localhost:8000
TEST_FRONTEND_URL=http://localhost:5173
TEST_EMAIL=testuser1@careerpilot.test
TEST_PASSWORD=TestPass123!
CHROME_HEADLESS=true
```

> ⚠️ Never commit `.env.test` — it is listed in `.gitignore`

---

## Running Tests

### All API Tests
```bash
pytest api_tests/ -v --html=selenium/reports/api_report.html
```

### Specific Module
```bash
pytest api_tests/test_auth.py -v
pytest api_tests/test_resume.py -v
```

### All UI Tests (requires frontend running)
```bash
pytest selenium/tests/ -v --html=selenium/reports/ui_report.html
```

### Skip AI Tests (when no OpenRouter key)
```bash
pytest api_tests/ -v -m "not skipif"
```

### View Report
```bash
start selenium/reports/api_report.html   # Windows
open selenium/reports/api_report.html    # Mac/Linux
```

---

## Test Files

### API Tests (`api_tests/`)

| File | Tests | Coverage |
|---|---|---|
| `conftest.py` | Fixtures | register, auth headers |
| `test_auth.py` | 15 | Register, Login, GetMe, Profile |
| `test_resume.py` | 8 | Upload, List, Rename, SetActive, Delete |
| `test_job.py` | 8 | JD Parse, Match Analyze, History |
| `test_interview.py` | 7 | Generate, Feedback, Sessions |
| `test_roadmap.py` | 7 | Generate, Progress (BVA), List |
| `test_chat.py` | 7 | Send, History, Context, Clear |
| `test_analytics.py` | 5 | Dashboard, Analytics, Security Headers |

### Selenium Tests (`selenium/tests/`)

| File | Tests | Coverage |
|---|---|---|
| `test_auth_ui.py` | 5 | Login, Invalid Login, Guard, Logout |
| `test_dashboard_ui.py` | 5 | Dashboard load, Navigation |

---

## Notes

- Screenshots on failure are saved automatically to `../../07_Screenshots/`
- Tests use timestamp-based emails to avoid conflicts between runs
- AI-dependent tests are decorated with `@pytest.mark.skipif` and skip gracefully
- All tests are independent and can run in any order
