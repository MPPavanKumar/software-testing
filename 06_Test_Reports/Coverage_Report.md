# Coverage Report
## CareerPilot AI — Software Testing Portfolio

**Date:** 2026-11-29  

---

## API Endpoint Coverage

| Endpoint | Method | Covered | Test File |
|---|---|---|---|
| `/api/v1/auth/register` | POST | ✅ | test_auth.py |
| `/api/v1/auth/login` | POST | ✅ | test_auth.py |
| `/api/v1/auth/me` | GET | ✅ | test_auth.py |
| `/api/v1/auth/profile` | PUT | ✅ | test_auth.py |
| `/api/v1/resume/upload` | POST | ✅ | test_resume.py |
| `/api/v1/resume/analyses` | GET | ✅ | test_resume.py |
| `/api/v1/resume/latest` | GET | ✅ | test_resume.py |
| `/api/v1/resume/analyses/{id}` | GET | ✅ | test_resume.py |
| `/api/v1/resume/{id}/rename` | PATCH | ✅ | test_resume.py |
| `/api/v1/resume/{id}/set-active` | PATCH | ✅ | test_resume.py |
| `/api/v1/resume/analyses/{id}` | DELETE | ✅ | test_resume.py |
| `/api/v1/jd/parse` | POST | ✅ | test_job.py |
| `/api/v1/jd` | GET | ✅ | test_job.py |
| `/api/v1/jd/{id}` | GET | ✅ | test_job.py |
| `/api/v1/jd/{id}` | DELETE | ⬜ | (via test_job, not explicit) |
| `/api/v1/match/analyze` | POST | ✅ | test_job.py |
| `/api/v1/match/history` | GET | ✅ | test_job.py |
| `/api/v1/interview/generate` | POST | ✅ | test_interview.py |
| `/api/v1/interview/feedback` | POST | ✅ | test_interview.py |
| `/api/v1/interview/{id}/evaluate-question` | POST | ⬜ | (AI-dependent) |
| `/api/v1/interview/{id}/complete` | POST | ⬜ | (AI-dependent) |
| `/api/v1/interview/sessions` | GET | ✅ | test_interview.py |
| `/api/v1/interview/{id}` | GET | ✅ | test_interview.py |
| `/api/v1/interview/{id}` | DELETE | ✅ | test_interview.py |
| `/api/v1/roadmap/generate` | POST | ✅ | test_roadmap.py |
| `/api/v1/roadmap` | GET | ✅ | test_roadmap.py |
| `/api/v1/roadmap/{id}` | GET | ⬜ | |
| `/api/v1/roadmap/{id}/progress` | PATCH | ✅ | test_roadmap.py |
| `/api/v1/roadmap/{id}` | DELETE | ⬜ | |
| `/api/v1/chat/send` | POST | ✅ | test_chat.py |
| `/api/v1/chat/history` | GET | ✅ | test_chat.py |
| `/api/v1/chat/context` | GET | ✅ | test_chat.py |
| `/api/v1/chat/history` | DELETE | ✅ | test_chat.py |
| `/api/v1/analytics/summary` | GET | ✅ | test_analytics.py |
| `/api/v1/dashboard/summary` | GET | ✅ | test_analytics.py |
| `/health` | GET | ✅ | test_analytics.py |

**API Coverage: 31/36 endpoints with dedicated tests = ~86%**

---

## Test Technique Coverage

| Technique | Fields Covered |
|---|---|
| EP | email, password, full_name, grad_year, file type, JD text, role, message, UUID |
| BVA | password(8), full_name(2,255), grad_year(2020,2035), JD text(20), message(1,4000), progress(0,100), display_name(1,255), role(2,255) |
| Decision Table | Login (4 rules), Register (5), Upload (5), Match (5), Protected Access (4), Interview (4), Progress (5) |
| State Transition | Auth states (3), Interview states (4), Resume active (4), Roadmap status (4) |

---

## Validation Rule Coverage

| Schema | Rule | Covered |
|---|---|---|
| RegisterRequest.email | EmailStr | ✅ |
| RegisterRequest.password | min_length=8 | ✅ |
| RegisterRequest.full_name | min=2, max=255 | ✅ |
| RegisterRequest.graduation_year | ge=2020, le=2035 | ✅ |
| ProfileUpdateRequest.graduation_year | ge=2020, le=2035 | ✅ |
| ResumeRenameRequest.display_name | min=1, max=255 | ✅ |
| JDParseRequest.title | min=2, max=255 | ✅ |
| JDParseRequest.raw_text | min=20 | ✅ |
| InterviewGenerateRequest.role | min=2, max=255 | ✅ |
| ChatMessageCreate.message | min=1, max=4000 | ✅ |
| RoadmapGenerateRequest.target_role | min=2, max=255 | ✅ |
| RoadmapProgressUpdate.progress_percentage | ge=0, le=100 | ✅ |
| InterviewAnswerFeedbackResponse.overall_score | ge=0, le=100 | ✅ |

**Validation Coverage: 13/13 = 100%**
