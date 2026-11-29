# Test Execution Summary
## CareerPilot AI — Software Testing Portfolio

**Document ID:** EX-CPAI-001  
**Version:** 1.1  
**Execution Date:** 2026-11-29  
**Environment:** Isolated Local Test Server (`http://127.0.0.1:8009`, SQLite test DB `test_careerpilot.db`, `OPENROUTER_API_KEY=""`)  

---

## Automated API Test Execution (Observed)

Executed `pytest api_tests/ -v --tb=short --html=selenium/reports/api_test_report.html --self-contained-html` against an isolated local FastAPI instance:

- **Total Collected:** 82 automated API test items
- **Passed:** 75 (91.5%)
- **Skipped:** 7 (8.5% — AI-dependent tests skipped cleanly when `OPENROUTER_API_KEY` is unset)
- **Failed / Errors:** 0 (0.0%)
- **Duration:** 16.72s
- **HTML Report:** `05_Test_Automation/selenium/reports/api_test_report.html`

## Automated Selenium UI Test Suite

- **Total Collected:** 19 UI test items across 6 test modules (`test_auth_ui.py`, `test_dashboard_ui.py`, `test_resume_ui.py`, `test_job_match_ui.py`, `test_interview_ui.py`, `test_profile_ui.py`)
- **Execution Status:** **NOT EXECUTED** in this environment (ChromeDriver download/launch timed out in headless runner; ready for local execution with cached ChromeDriver).

---

## Functional Test Case Execution Summary (40 Test Cases)

| Status | Count | Percentage |
|---|---|---|
| ✅ PASSED | 29 | 72.5% |
| ❌ FAILED | 0 | 0.0% |
| 🚫 BLOCKED (AI key required) | 9 | 22.5% |
| ⬜ NOT EXECUTED (requires uploaded resume) | 2 | 5.0% |
| **TOTAL** | **40** | **100.0%** |

Detailed per-case results, timestamps, and evidence are recorded in `03_Test_Execution/Test_Execution_Report.xlsx`.

---

## Blocked & Not Executed Test Cases

| TC-ID | Status | Reason |
|---|---|---|
| TC-016 | BLOCKED | Resume AI analysis requires `OPENROUTER_API_KEY` |
| TC-020 | NOT EXECUTED | Rename resume requires an uploaded resume from TC-016 |
| TC-022 | BLOCKED | Set active resume requires 2 uploaded resumes from TC-016 |
| TC-023 | NOT EXECUTED | Cross-user resume access requires an uploaded resume from TC-016 |
| TC-024 | BLOCKED | JD skill extraction requires `OPENROUTER_API_KEY` |
| TC-027 | BLOCKED | Resume-JD match analysis requires `OPENROUTER_API_KEY` |
| TC-029 | BLOCKED | Interview question generation requires `OPENROUTER_API_KEY` |
| TC-031 | BLOCKED | Interview session completion requires AI session from TC-029 |
| TC-032 | BLOCKED | Roadmap generation requires `OPENROUTER_API_KEY` |
| TC-035 | BLOCKED | AI Copilot chat response requires `OPENROUTER_API_KEY` |
| TC-037 | BLOCKED | AI Copilot 4000-char boundary requires `OPENROUTER_API_KEY` |

---

*Detailed workbook: `03_Test_Execution/Test_Execution_Report.xlsx`*
