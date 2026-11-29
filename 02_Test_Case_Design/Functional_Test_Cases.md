# Functional Test Cases
## CareerPilot AI — Software Testing Portfolio

**Document ID:** TC-CPAI-001  
**Version:** 1.0  
**Date:** 2026-11-29  
**Total Test Cases:** 40  

---

## Module 1: User Authentication

### TC-001
| Field | Detail |
|---|---|
| **Test Case ID** | TC-001 |
| **Module** | Authentication |
| **Test Scenario** | Register a new user with valid data |
| **Preconditions** | Backend running; email not already registered |
| **Test Steps** | 1. POST /api/v1/auth/register with valid email, password (≥8), full_name (≥2) |
| **Test Data** | `{"email":"new@test.com","password":"TestPass1","full_name":"Test User"}` |
| **Expected Result** | HTTP 201; response contains `access_token` and `user.id` |
| **Actual Result** | Not Executed |
| **Status** | NOT EXECUTED |
| **Priority** | P1 |
| **Technique** | EP-01-V1 |

### TC-002
| Field | Detail |
|---|---|
| **Test Case ID** | TC-002 |
| **Module** | Authentication |
| **Test Scenario** | Register with duplicate email |
| **Preconditions** | Email already exists in database |
| **Test Steps** | 1. POST /api/v1/auth/register with an already-registered email |
| **Test Data** | `{"email":"existing@test.com","password":"TestPass1","full_name":"Test User"}` |
| **Expected Result** | HTTP 409; detail = "An account with this email already exists." |
| **Actual Result** | Not Executed |
| **Status** | NOT EXECUTED |
| **Priority** | P1 |
| **Technique** | EP-01-I4 |

### TC-003
| Field | Detail |
|---|---|
| **Test Case ID** | TC-003 |
| **Module** | Authentication |
| **Test Scenario** | Register with password of exactly 8 characters (minimum boundary) |
| **Preconditions** | Backend running |
| **Test Steps** | 1. POST /api/v1/auth/register with password = "Passw0rd" (8 chars) |
| **Test Data** | `{"email":"bva@test.com","password":"Passw0rd","full_name":"BVA User"}` |
| **Expected Result** | HTTP 201; registration succeeds |
| **Actual Result** | Not Executed |
| **Status** | NOT EXECUTED |
| **Priority** | P2 |
| **Technique** | BVA-01-03 |

### TC-004
| Field | Detail |
|---|---|
| **Test Case ID** | TC-004 |
| **Module** | Authentication |
| **Test Scenario** | Register with password of 7 characters (below minimum boundary) |
| **Preconditions** | Backend running |
| **Test Steps** | 1. POST /api/v1/auth/register with password = "Pass123" (7 chars) |
| **Test Data** | `{"email":"bva2@test.com","password":"Pass123","full_name":"BVA User"}` |
| **Expected Result** | HTTP 422; validation error on password field |
| **Actual Result** | Not Executed |
| **Status** | NOT EXECUTED |
| **Priority** | P2 |
| **Technique** | BVA-01-02 |

### TC-005
| Field | Detail |
|---|---|
| **Test Case ID** | TC-005 |
| **Module** | Authentication |
| **Test Scenario** | Register with invalid email format |
| **Preconditions** | Backend running |
| **Test Steps** | 1. POST /api/v1/auth/register with email = "notanemail" |
| **Test Data** | `{"email":"notanemail","password":"TestPass1","full_name":"Test"}` |
| **Expected Result** | HTTP 422; email validation error |
| **Actual Result** | Not Executed |
| **Status** | NOT EXECUTED |
| **Priority** | P1 |
| **Technique** | EP-01-I1 |

### TC-006
| Field | Detail |
|---|---|
| **Test Case ID** | TC-006 |
| **Module** | Authentication |
| **Test Scenario** | Login with valid credentials |
| **Preconditions** | Test account registered |
| **Test Steps** | 1. POST /api/v1/auth/login with correct email and password |
| **Test Data** | `{"email":"testuser@test.com","password":"TestPass1"}` |
| **Expected Result** | HTTP 200; access_token returned; user object in response |
| **Actual Result** | Not Executed |
| **Status** | NOT EXECUTED |
| **Priority** | P1 |
| **Technique** | DT-01-R1 |

### TC-007
| Field | Detail |
|---|---|
| **Test Case ID** | TC-007 |
| **Module** | Authentication |
| **Test Scenario** | Login with wrong password |
| **Preconditions** | Test account registered |
| **Test Steps** | 1. POST /api/v1/auth/login with correct email, wrong password |
| **Test Data** | `{"email":"testuser@test.com","password":"WrongPass"}` |
| **Expected Result** | HTTP 401; detail = "Invalid email or password." |
| **Actual Result** | Not Executed |
| **Status** | NOT EXECUTED |
| **Priority** | P1 |
| **Technique** | DT-01-R4 |

### TC-008
| Field | Detail |
|---|---|
| **Test Case ID** | TC-008 |
| **Module** | Authentication |
| **Test Scenario** | Access protected endpoint without Authorization header |
| **Preconditions** | Backend running |
| **Test Steps** | 1. GET /api/v1/auth/me without any Authorization header |
| **Test Data** | No headers |
| **Expected Result** | HTTP 401; detail = "Authentication required. Please log in." |
| **Actual Result** | Not Executed |
| **Status** | NOT EXECUTED |
| **Priority** | P1 |
| **Technique** | EP-11-I1, ST-01-T4 |

### TC-009
| Field | Detail |
|---|---|
| **Test Case ID** | TC-009 |
| **Module** | Authentication |
| **Test Scenario** | Access protected endpoint with malformed token |
| **Preconditions** | Backend running |
| **Test Steps** | 1. GET /api/v1/auth/me with header `Authorization: Bearer invalid.token.here` |
| **Test Data** | `Authorization: Bearer not.a.real.token` |
| **Expected Result** | HTTP 401; auth required |
| **Actual Result** | Not Executed |
| **Status** | NOT EXECUTED |
| **Priority** | P1 |
| **Technique** | EP-11-I2 |

### TC-010
| Field | Detail |
|---|---|
| **Test Case ID** | TC-010 |
| **Module** | Authentication |
| **Test Scenario** | Get current user profile with valid token |
| **Preconditions** | User registered and logged in; valid JWT obtained |
| **Test Steps** | 1. GET /api/v1/auth/me with valid Bearer token |
| **Test Data** | `Authorization: Bearer <valid_token>` |
| **Expected Result** | HTTP 200; response contains id, email, full_name |
| **Actual Result** | Not Executed |
| **Status** | NOT EXECUTED |
| **Priority** | P1 |
| **Technique** | ST-01-T5 |

### TC-011
| Field | Detail |
|---|---|
| **Test Case ID** | TC-011 |
| **Module** | Authentication |
| **Test Scenario** | Update user profile with valid data |
| **Preconditions** | User logged in with valid token |
| **Test Steps** | 1. PUT /api/v1/auth/profile with updated full_name and college |
| **Test Data** | `{"full_name":"Updated Name","college":"MIT","graduation_year":2025}` |
| **Expected Result** | HTTP 200; returned user has updated values |
| **Actual Result** | Not Executed |
| **Status** | NOT EXECUTED |
| **Priority** | P2 |
| **Technique** | EP |

### TC-012
| Field | Detail |
|---|---|
| **Test Case ID** | TC-012 |
| **Module** | Authentication |
| **Test Scenario** | Register with graduation_year at minimum boundary (2020) |
| **Preconditions** | Backend running |
| **Test Steps** | 1. POST /api/v1/auth/register with graduation_year = 2020 |
| **Test Data** | `{"email":"yr@test.com","password":"TestPass1","full_name":"Year User","graduation_year":2020}` |
| **Expected Result** | HTTP 201; success |
| **Actual Result** | Not Executed |
| **Status** | NOT EXECUTED |
| **Priority** | P2 |
| **Technique** | BVA-03-02 |

### TC-013
| Field | Detail |
|---|---|
| **Test Case ID** | TC-013 |
| **Module** | Authentication |
| **Test Scenario** | Register with graduation_year below minimum (2019) |
| **Preconditions** | Backend running |
| **Test Steps** | 1. POST /api/v1/auth/register with graduation_year = 2019 |
| **Test Data** | `{"email":"yr2@test.com","password":"TestPass1","full_name":"Year User","graduation_year":2019}` |
| **Expected Result** | HTTP 422; validation error on graduation_year |
| **Actual Result** | Not Executed |
| **Status** | NOT EXECUTED |
| **Priority** | P2 |
| **Technique** | BVA-03-01 |

---

## Module 2: Dashboard

### TC-014
| Field | Detail |
|---|---|
| **Test Case ID** | TC-014 |
| **Module** | Dashboard |
| **Test Scenario** | Get dashboard summary for authenticated user |
| **Preconditions** | User logged in |
| **Test Steps** | 1. GET /api/v1/dashboard/summary with valid token |
| **Test Data** | Valid Bearer token |
| **Expected Result** | HTTP 200; response contains dashboard metrics object |
| **Actual Result** | Not Executed |
| **Status** | NOT EXECUTED |
| **Priority** | P1 |
| **Technique** | EP |

### TC-015
| Field | Detail |
|---|---|
| **Test Case ID** | TC-015 |
| **Module** | Dashboard |
| **Test Scenario** | Get dashboard summary without authentication |
| **Preconditions** | Backend running |
| **Test Steps** | 1. GET /api/v1/dashboard/summary without Authorization header |
| **Test Data** | No token |
| **Expected Result** | HTTP 401 |
| **Actual Result** | Not Executed |
| **Status** | NOT EXECUTED |
| **Priority** | P1 |
| **Technique** | EP-11-I1 |

---

## Module 3: Resume Analyzer

### TC-016
| Field | Detail |
|---|---|
| **Test Case ID** | TC-016 |
| **Module** | Resume Analyzer |
| **Test Scenario** | Upload valid PDF resume |
| **Preconditions** | User authenticated; valid PDF file available; OPENROUTER_API_KEY set |
| **Test Steps** | 1. POST /api/v1/resume/upload with multipart/form-data containing PDF |
| **Test Data** | File: `test_resume.pdf` (valid PDF, <5MB) |
| **Expected Result** | HTTP 201; AnalysisStatus with ats_score, skills_detected, suggestions |
| **Actual Result** | Not Executed |
| **Status** | NOT EXECUTED |
| **Priority** | P1 |
| **Technique** | EP-05-V1, DT-03-R1 |

### TC-017
| Field | Detail |
|---|---|
| **Test Case ID** | TC-017 |
| **Module** | Resume Analyzer |
| **Test Scenario** | Upload non-PDF file (txt) |
| **Preconditions** | User authenticated |
| **Test Steps** | 1. POST /api/v1/resume/upload with a .txt file |
| **Test Data** | File: `test_resume.txt` |
| **Expected Result** | HTTP 422; rejection with file type error |
| **Actual Result** | Not Executed |
| **Status** | NOT EXECUTED |
| **Priority** | P1 |
| **Technique** | EP-05-I1, DT-03-R4 |

### TC-018
| Field | Detail |
|---|---|
| **Test Case ID** | TC-018 |
| **Module** | Resume Analyzer |
| **Test Scenario** | Upload resume without authentication |
| **Preconditions** | Backend running |
| **Test Steps** | 1. POST /api/v1/resume/upload without Authorization header |
| **Test Data** | PDF file + no token |
| **Expected Result** | HTTP 401 |
| **Actual Result** | Not Executed |
| **Status** | NOT EXECUTED |
| **Priority** | P1 |
| **Technique** | DT-03-R2 |

### TC-019
| Field | Detail |
|---|---|
| **Test Case ID** | TC-019 |
| **Module** | Resume Analyzer |
| **Test Scenario** | List all resume analyses |
| **Preconditions** | User authenticated; at least one resume uploaded |
| **Test Steps** | 1. GET /api/v1/resume/analyses with valid token |
| **Test Data** | Valid Bearer token |
| **Expected Result** | HTTP 200; list of ResumeListItem objects |
| **Actual Result** | Not Executed |
| **Status** | NOT EXECUTED |
| **Priority** | P1 |
| **Technique** | EP |

### TC-020
| Field | Detail |
|---|---|
| **Test Case ID** | TC-020 |
| **Module** | Resume Analyzer |
| **Test Scenario** | Rename resume with valid display_name (1 char — minimum boundary) |
| **Preconditions** | Resume uploaded; valid token |
| **Test Steps** | 1. PATCH /api/v1/resume/{id}/rename with display_name = "R" |
| **Test Data** | `{"display_name":"R"}` |
| **Expected Result** | HTTP 200; display_name updated to "R" |
| **Actual Result** | Not Executed |
| **Status** | NOT EXECUTED |
| **Priority** | P2 |
| **Technique** | BVA-07-02 |

### TC-021
| Field | Detail |
|---|---|
| **Test Case ID** | TC-021 |
| **Module** | Resume Analyzer |
| **Test Scenario** | Rename resume with empty display_name |
| **Preconditions** | Resume uploaded; valid token |
| **Test Steps** | 1. PATCH /api/v1/resume/{id}/rename with display_name = "" |
| **Test Data** | `{"display_name":""}` |
| **Expected Result** | HTTP 422; validation error |
| **Actual Result** | Not Executed |
| **Status** | NOT EXECUTED |
| **Priority** | P2 |
| **Technique** | BVA-07-01 |

### TC-022
| Field | Detail |
|---|---|
| **Test Case ID** | TC-022 |
| **Module** | Resume Analyzer |
| **Test Scenario** | Set a resume as active |
| **Preconditions** | At least 2 resumes uploaded; valid token |
| **Test Steps** | 1. PATCH /api/v1/resume/{id}/set-active for a non-active resume; 2. GET /resume/analyses and verify only one is_active=true |
| **Test Data** | Valid resume UUID |
| **Expected Result** | HTTP 200; targeted resume is_active=true; others is_active=false |
| **Actual Result** | Not Executed |
| **Status** | NOT EXECUTED |
| **Priority** | P1 |
| **Technique** | ST-03-T3 |

### TC-023
| Field | Detail |
|---|---|
| **Test Case ID** | TC-023 |
| **Module** | Resume Analyzer |
| **Test Scenario** | Access another user''s resume by ID |
| **Preconditions** | Two test users registered; User A has a resume |
| **Test Steps** | 1. Use User B token; 2. GET /api/v1/resume/analyses/{user_A_resume_id} |
| **Test Data** | User B token + User A resume UUID |
| **Expected Result** | HTTP 404; not found (authorization isolation) |
| **Actual Result** | Not Executed |
| **Status** | NOT EXECUTED |
| **Priority** | P1 |
| **Technique** | EP-12-I2 |

---

## Module 4: Company Match

### TC-024
| Field | Detail |
|---|---|
| **Test Case ID** | TC-024 |
| **Module** | Company Match |
| **Test Scenario** | Parse a valid job description |
| **Preconditions** | User authenticated; OPENROUTER_API_KEY set |
| **Test Steps** | 1. POST /api/v1/jd/parse with title, company_name, and raw_text ≥ 20 chars |
| **Test Data** | `{"title":"Python Dev","company_name":"Acme","raw_text":"We are looking for a senior Python developer with 3+ years of experience in Django and REST APIs."}` |
| **Expected Result** | HTTP 201; JD stored with extracted_skills and keywords |
| **Actual Result** | Not Executed |
| **Status** | NOT EXECUTED |
| **Priority** | P1 |
| **Technique** | EP-06-V1 |

### TC-025
| Field | Detail |
|---|---|
| **Test Case ID** | TC-025 |
| **Module** | Company Match |
| **Test Scenario** | Parse JD with raw_text shorter than 20 characters |
| **Preconditions** | User authenticated |
| **Test Steps** | 1. POST /api/v1/jd/parse with raw_text = "Short JD" (8 chars) |
| **Test Data** | `{"title":"Dev","raw_text":"Short JD"}` |
| **Expected Result** | HTTP 422; validation error on raw_text |
| **Actual Result** | Not Executed |
| **Status** | NOT EXECUTED |
| **Priority** | P1 |
| **Technique** | EP-06-I1, BVA-04-02 |

### TC-026
| Field | Detail |
|---|---|
| **Test Case ID** | TC-026 |
| **Module** | Company Match |
| **Test Scenario** | Parse JD with raw_text exactly 20 characters (minimum boundary) |
| **Preconditions** | User authenticated |
| **Test Steps** | 1. POST /api/v1/jd/parse with raw_text = "Software job posting" (20 chars) |
| **Test Data** | `{"title":"Role","raw_text":"Software job posting"}` |
| **Expected Result** | HTTP 201; JD stored |
| **Actual Result** | Not Executed |
| **Status** | NOT EXECUTED |
| **Priority** | P2 |
| **Technique** | BVA-04-03 |

### TC-027
| Field | Detail |
|---|---|
| **Test Case ID** | TC-027 |
| **Module** | Company Match |
| **Test Scenario** | Analyze resume vs job description |
| **Preconditions** | Resume uploaded and JD parsed; OPENROUTER_API_KEY set |
| **Test Steps** | 1. POST /api/v1/match/analyze with resume_id and jd_id |
| **Test Data** | `{"resume_id":"<uuid>","jd_id":"<uuid>"}` |
| **Expected Result** | HTTP 201; match_score (0-100), matching_skills, missing_skills, recommendations |
| **Actual Result** | Not Executed |
| **Status** | NOT EXECUTED |
| **Priority** | P1 |
| **Technique** | DT-04-R1 |

### TC-028
| Field | Detail |
|---|---|
| **Test Case ID** | TC-028 |
| **Module** | Company Match |
| **Test Scenario** | Analyze without providing jd_id or raw_jd_text |
| **Preconditions** | User authenticated |
| **Test Steps** | 1. POST /api/v1/match/analyze with only resume_id, no jd_id or raw_jd_text |
| **Test Data** | `{"resume_id":"<uuid>"}` |
| **Expected Result** | HTTP 422; JD data required |
| **Actual Result** | Not Executed |
| **Status** | NOT EXECUTED |
| **Priority** | P2 |
| **Technique** | DT-04-R5 |

---

## Module 5: Mock Interview

### TC-029
| Field | Detail |
|---|---|
| **Test Case ID** | TC-029 |
| **Module** | Mock Interview |
| **Test Scenario** | Generate interview session with valid role |
| **Preconditions** | User authenticated; OPENROUTER_API_KEY set |
| **Test Steps** | 1. POST /api/v1/interview/generate with role="Software Engineer" |
| **Test Data** | `{"role":"Software Engineer","company_name":"Google"}` |
| **Expected Result** | HTTP 201; session with 5 questions (hr, technical, dsa types) |
| **Actual Result** | Not Executed |
| **Status** | NOT EXECUTED |
| **Priority** | P1 |
| **Technique** | ST-02-T1 |

### TC-030
| Field | Detail |
|---|---|
| **Test Case ID** | TC-030 |
| **Module** | Mock Interview |
| **Test Scenario** | Generate interview with role of 1 character (below minimum) |
| **Preconditions** | User authenticated |
| **Test Steps** | 1. POST /api/v1/interview/generate with role = "A" |
| **Test Data** | `{"role":"A"}` |
| **Expected Result** | HTTP 422; validation error on role field |
| **Actual Result** | Not Executed |
| **Status** | NOT EXECUTED |
| **Priority** | P2 |
| **Technique** | BVA-08-02 |

### TC-031
| Field | Detail |
|---|---|
| **Test Case ID** | TC-031 |
| **Module** | Mock Interview |
| **Test Scenario** | Complete interview session and check final scores |
| **Preconditions** | Interview session in in_progress state; at least one question evaluated |
| **Test Steps** | 1. POST /api/v1/interview/{id}/complete; 2. Verify overall_score, hr_score, technical_score, dsa_score present |
| **Test Data** | Valid session UUID |
| **Expected Result** | HTTP 200; overall_score, hr_score, technical_score, dsa_score, strengths, weaknesses returned |
| **Actual Result** | Not Executed |
| **Status** | NOT EXECUTED |
| **Priority** | P1 |
| **Technique** | ST-02-T3 |

---

## Module 6: Learning Roadmap

### TC-032
| Field | Detail |
|---|---|
| **Test Case ID** | TC-032 |
| **Module** | Learning Roadmap |
| **Test Scenario** | Generate roadmap with valid target_role |
| **Preconditions** | User authenticated; OPENROUTER_API_KEY set |
| **Test Steps** | 1. POST /api/v1/roadmap/generate with target_role="Full Stack Developer" |
| **Test Data** | `{"target_role":"Full Stack Developer"}` |
| **Expected Result** | HTTP 201; roadmap with 4-week plan, courses, resources, projects |
| **Actual Result** | Not Executed |
| **Status** | NOT EXECUTED |
| **Priority** | P1 |
| **Technique** | EP |

### TC-033
| Field | Detail |
|---|---|
| **Test Case ID** | TC-033 |
| **Module** | Learning Roadmap |
| **Test Scenario** | Update roadmap progress to 100 (maximum boundary) |
| **Preconditions** | Roadmap generated; valid token |
| **Test Steps** | 1. PATCH /api/v1/roadmap/{id}/progress with progress_percentage=100 |
| **Test Data** | `{"progress_percentage":100}` |
| **Expected Result** | HTTP 200; progress_percentage=100 |
| **Actual Result** | Not Executed |
| **Status** | NOT EXECUTED |
| **Priority** | P2 |
| **Technique** | BVA-06-06 |

### TC-034
| Field | Detail |
|---|---|
| **Test Case ID** | TC-034 |
| **Module** | Learning Roadmap |
| **Test Scenario** | Update roadmap progress to 101 (above maximum boundary) |
| **Preconditions** | Roadmap generated; valid token |
| **Test Steps** | 1. PATCH /api/v1/roadmap/{id}/progress with progress_percentage=101 |
| **Test Data** | `{"progress_percentage":101}` |
| **Expected Result** | HTTP 422; validation error |
| **Actual Result** | Not Executed |
| **Status** | NOT EXECUTED |
| **Priority** | P2 |
| **Technique** | BVA-06-07 |

---

## Module 7: AI Career Copilot

### TC-035
| Field | Detail |
|---|---|
| **Test Case ID** | TC-035 |
| **Module** | AI Career Copilot |
| **Test Scenario** | Send a valid message to copilot |
| **Preconditions** | User authenticated; OPENROUTER_API_KEY set |
| **Test Steps** | 1. POST /api/v1/chat/send with message = "How do I prepare for a Python interview?" |
| **Test Data** | `{"message":"How do I prepare for a Python interview?","category":"interview"}` |
| **Expected Result** | HTTP 201; response contains AI reply message |
| **Actual Result** | Not Executed |
| **Status** | NOT EXECUTED |
| **Priority** | P1 |
| **Technique** | EP-09-V1 |

### TC-036
| Field | Detail |
|---|---|
| **Test Case ID** | TC-036 |
| **Module** | AI Career Copilot |
| **Test Scenario** | Send empty message |
| **Preconditions** | User authenticated |
| **Test Steps** | 1. POST /api/v1/chat/send with message = "" |
| **Test Data** | `{"message":""}` |
| **Expected Result** | HTTP 422; validation error on message field |
| **Actual Result** | Not Executed |
| **Status** | NOT EXECUTED |
| **Priority** | P2 |
| **Technique** | EP-09-I1, BVA-05-01 |

### TC-037
| Field | Detail |
|---|---|
| **Test Case ID** | TC-037 |
| **Module** | AI Career Copilot |
| **Test Scenario** | Send message of exactly 4000 characters (maximum boundary) |
| **Preconditions** | User authenticated; OPENROUTER_API_KEY set |
| **Test Steps** | 1. POST /api/v1/chat/send with message of exactly 4000 characters |
| **Test Data** | `{"message":"A" * 4000}` |
| **Expected Result** | HTTP 201; response received |
| **Actual Result** | Not Executed |
| **Status** | NOT EXECUTED |
| **Priority** | P2 |
| **Technique** | BVA-05-05 |

### TC-038
| Field | Detail |
|---|---|
| **Test Case ID** | TC-038 |
| **Module** | AI Career Copilot |
| **Test Scenario** | Clear chat history |
| **Preconditions** | User authenticated; chat history exists |
| **Test Steps** | 1. DELETE /api/v1/chat/history; 2. GET /api/v1/chat/history |
| **Test Data** | Valid Bearer token |
| **Expected Result** | DELETE returns 200 with message; GET returns empty messages list |
| **Actual Result** | Not Executed |
| **Status** | NOT EXECUTED |
| **Priority** | P2 |
| **Technique** | EP |

---

## Module 8: Analytics

### TC-039
| Field | Detail |
|---|---|
| **Test Case ID** | TC-039 |
| **Module** | Analytics |
| **Test Scenario** | Get analytics summary for authenticated user |
| **Preconditions** | User authenticated |
| **Test Steps** | 1. GET /api/v1/analytics/summary with valid token |
| **Test Data** | Valid Bearer token |
| **Expected Result** | HTTP 200; response with placement readiness score and sub-metrics |
| **Actual Result** | Not Executed |
| **Status** | NOT EXECUTED |
| **Priority** | P1 |
| **Technique** | EP |

---

## Module 9: Security

### TC-040
| Field | Detail |
|---|---|
| **Test Case ID** | TC-040 |
| **Module** | Security |
| **Test Scenario** | Verify security headers on API response |
| **Preconditions** | Backend running |
| **Test Steps** | 1. GET /health; 2. Inspect response headers |
| **Test Data** | No auth required |
| **Expected Result** | Response contains: X-Frame-Options=DENY, X-Content-Type-Options=nosniff, X-XSS-Protection=1; mode=block, Referrer-Policy=strict-origin-when-cross-origin |
| **Actual Result** | Not Executed |
| **Status** | NOT EXECUTED |
| **Priority** | P1 |
| **Technique** | Manual / Security |

---

## Test Case Summary

| Module | Total TCs | P1 | P2 | P3 |
|---|---|---|---|---|
| Authentication | 13 (TC-001 to TC-013) | 8 | 5 | 0 |
| Dashboard | 2 (TC-014, TC-015) | 2 | 0 | 0 |
| Resume Analyzer | 8 (TC-016 to TC-023) | 5 | 3 | 0 |
| Company Match | 5 (TC-024 to TC-028) | 3 | 2 | 0 |
| Mock Interview | 3 (TC-029 to TC-031) | 2 | 1 | 0 |
| Learning Roadmap | 3 (TC-032 to TC-034) | 1 | 2 | 0 |
| AI Career Copilot | 4 (TC-035 to TC-038) | 1 | 3 | 0 |
| Analytics | 1 (TC-039) | 1 | 0 | 0 |
| Security | 1 (TC-040) | 1 | 0 | 0 |
| **TOTAL** | **40** | **24** | **16** | **0** |

---

*Document end — Functional Test Cases v1.0*
