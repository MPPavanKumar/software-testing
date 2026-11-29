# PROJECT_ANALYSIS.md
# CareerPilot AI — Software Testing Project Analysis

**Document Version:** 1.0  
**Analysis Date:** 2026-11-29  
**Analyst Role:** Senior Software Testing & Automation Engineer  
**Source:** Direct inspection of `h:\software_testing` repository  

---

## 1. Project Overview

**Application Name:** CareerPilot AI  
**Type:** AI-Powered Placement Readiness Platform  
**Purpose:** Helps engineering students and job seekers prepare for placements by analyzing their resumes, matching them against job descriptions, running AI mock interviews, generating personalized learning roadmaps, and providing career analytics.

---

## 2. Technology Stack (Confirmed by Source Inspection)

### Backend

| Component | Technology | Version |
|---|---|---|
| Framework | FastAPI | 0.115.0 |
| Language | Python | 3.13 |
| ORM | SQLAlchemy (async) | 2.0.41 |
| Database (dev) | SQLite + aiosqlite | auto-detected |
| Database (prod) | PostgreSQL 16 + asyncpg | 0.30.0 |
| Migrations | Alembic | 1.13.3 |
| Auth | python-jose (JWT HS256) + bcrypt | 3.3.0 / 4.3.0 |
| Validation | Pydantic v2 + pydantic-settings | 2.13.4 / 2.5.2 |
| AI Provider | OpenRouter API (via openai SDK) | ≥1.50.0 |
| PDF Parsing | pdfplumber | 0.11.4 |
| File uploads | python-multipart | 0.0.12 |
| Email validation | email-validator | 2.2.0 |
| Async file I/O | aiofiles | 24.1.0 |

### Frontend

| Component | Technology | Version |
|---|---|---|
| Framework | React | 19.2.7 |
| Language | TypeScript | ~6.0.2 |
| Build Tool | Vite | 8.1.1 |
| Styling | Tailwind CSS | 3.4.19 |
| State Management | Zustand (with localStorage persist) | 5.0.14 |
| Data Fetching | TanStack React Query v5 | 5.101.4 |
| Forms | React Hook Form + Zod | 7.82.0 / 4.4.3 |
| HTTP Client | Axios | 1.18.1 |
| Routing | React Router DOM | 7.18.1 |
| Icons | Lucide React | 1.25.0 |
| Notifications | react-hot-toast | 2.6.0 |
| File Drop | react-dropzone | 19.1.1 |

### Infrastructure

| Component | Technology |
|---|---|
| Dev DB Container | Docker Compose (postgres:16-alpine) |
| Cloud Deployment | Render.com |
| AI Model (default) | google/gemma-4-26b-a4b-it:free (OpenRouter) |

---

## 3. Repository Structure (Confirmed)

```
h:\software_testing\
├── docker-compose.yml              # Postgres dev container
├── render.yaml                     # Render.com deployment config
├── .env.example                    # Environment variable template
├── .gitignore
├── runtime.txt
│
├── backend/
│   ├── main.py                     # FastAPI app entry point
│   ├── requirements.txt
│   ├── alembic.ini
│   ├── alembic/                    # DB migration scripts
│   ├── core/
│   │   ├── config.py               # Settings (Pydantic BaseSettings)
│   │   ├── database.py             # Async SQLAlchemy engine + session
│   │   └── security.py             # JWT create/decode, password hash
│   ├── middleware/
│   │   └── auth_middleware.py      # Bearer JWT dependency (get_current_user)
│   ├── models/                     # SQLAlchemy ORM models
│   │   ├── user.py
│   │   ├── resume.py
│   │   ├── job_description.py
│   │   ├── job_match.py
│   │   ├── interview.py
│   │   ├── learning_roadmap.py
│   │   └── chat.py
│   ├── schemas/                    # Pydantic request/response schemas
│   │   ├── auth.py
│   │   ├── resume.py
│   │   ├── job.py
│   │   ├── interview.py
│   │   ├── roadmap.py
│   │   ├── chat.py
│   │   ├── analytics.py
│   │   └── dashboard.py
│   ├── routers/                    # FastAPI route handlers
│   │   ├── auth.py
│   │   ├── resume.py
│   │   ├── job.py
│   │   ├── interview.py
│   │   ├── roadmap.py
│   │   ├── chat.py
│   │   ├── analytics.py
│   │   └── dashboard.py
│   ├── services/                   # Business logic layer
│   │   ├── ai_service.py
│   │   ├── auth_service.py
│   │   ├── resume_service.py
│   │   ├── job_service.py
│   │   ├── interview_service.py
│   │   ├── roadmap_service.py
│   │   ├── chat_service.py
│   │   ├── analytics_service.py
│   │   └── dashboard_service.py
│   ├── prompts/                    # AI prompt templates
│   └── utils/
│
└── frontend/
    ├── package.json
    ├── vite.config.ts
    ├── tailwind.config.js
    └── src/
        ├── App.tsx                 # Route definitions + Auth/Guest guards
        ├── main.tsx
        ├── store/
        │   └── authStore.ts        # Zustand auth store (localStorage persist)
        ├── api/                    # Axios API client modules
        ├── hooks/                  # TanStack Query custom hooks
        │   ├── useAuth.ts
        │   ├── useResume.ts
        │   ├── useJobMatch.ts
        │   ├── useInterview.ts
        │   ├── useRoadmap.ts
        │   ├── useChat.ts
        │   ├── useDashboard.ts
        │   └── useAnalytics.ts
        ├── pages/
        │   ├── DashboardPage.tsx
        │   ├── ResumePage.tsx
        │   ├── JobMatchPage.tsx
        │   ├── InterviewPage.tsx
        │   ├── RoadmapPage.tsx
        │   ├── ChatbotPage.tsx
        │   ├── AnalyticsPage.tsx
        │   ├── ProfilePage.tsx
        │   └── auth/
        │       ├── LoginPage.tsx
        │       └── RegisterPage.tsx
        ├── components/
        │   ├── layout/AppLayout.tsx
        │   └── ui/
        │       ├── Button.tsx
        │       ├── Card.tsx
        │       ├── Input.tsx
        │       ├── Badge.tsx
        │       ├── Spinner.tsx
        │       └── Skeleton.tsx
        ├── types/                  # TypeScript interfaces
        └── lib/
            ├── apiError.ts         # Shared Axios error parser
            └── validations/
                └── auth.ts         # Zod schemas (login, register, profile)
```

---

## 4. All API Endpoints (Confirmed by Router Inspection)

**Base URL:** `http://localhost:8000/api/v1`  
**API Docs:** `http://localhost:8000/docs` (Swagger UI)  

### 4.1 Authentication — `/api/v1/auth`

| Method | Endpoint | Auth Required | Description |
|---|---|---|---|
| POST | `/auth/register` | No | Register new user; returns JWT + user object |
| POST | `/auth/login` | No | Authenticate user; returns JWT + user object |
| GET | `/auth/me` | Yes (Bearer JWT) | Get current user profile |
| PUT | `/auth/profile` | Yes (Bearer JWT) | Update profile fields (partial update) |

### 4.2 Resume Analyzer — `/api/v1/resume`

| Method | Endpoint | Auth Required | Description |
|---|---|---|---|
| POST | `/resume/upload` | Yes | Upload PDF (multipart/form-data), AI analysis, returns AnalysisStatus |
| GET | `/resume/analyses` | Yes | List all user's resume analyses (active first) |
| GET | `/resume/latest` | Yes | Get active/latest resume or null |
| GET | `/resume/analyses/{analysis_id}` | Yes | Get specific resume analysis by UUID |
| PATCH | `/resume/{analysis_id}/rename` | Yes | Rename display_name of a resume |
| PATCH | `/resume/{analysis_id}/set-active` | Yes | Set resume as active (unsets all others) |
| DELETE | `/resume/analyses/{analysis_id}` | Yes | Delete a resume analysis by UUID |

### 4.3 Job Description & Matching — `/api/v1`

| Method | Endpoint | Auth Required | Description |
|---|---|---|---|
| POST | `/jd/parse` | Yes | Parse and store a Job Description |
| GET | `/jd` | Yes | List all user's saved JDs |
| GET | `/jd/{jd_id}` | Yes | Get a specific JD by UUID |
| DELETE | `/jd/{jd_id}` | Yes | Delete a JD by UUID |
| POST | `/match/analyze` | Yes | Analyze resume vs. JD — returns match score + skill gap |
| GET | `/match/history` | Yes | Get user's match history |

### 4.4 Mock Interviews — `/api/v1/interview`

| Method | Endpoint | Auth Required | Description |
|---|---|---|---|
| POST | `/interview/generate` | Yes | Generate 5 AI interview questions, start session |
| POST | `/interview/feedback` | Yes | Evaluate a single answer; returns multi-metric AI feedback |
| POST | `/interview/{session_id}/evaluate-question` | Yes | Evaluate a specific question in an existing session |
| POST | `/interview/{session_id}/complete` | Yes | Complete session, generate final multi-metric report |
| GET | `/interview/sessions` | Yes | Get all user's interview sessions |
| GET | `/interview/{session_id}` | Yes | Get a specific session by UUID |
| DELETE | `/interview/{session_id}` | Yes | Delete a session by UUID |

### 4.5 Learning Roadmap — `/api/v1/roadmap`

| Method | Endpoint | Auth Required | Description |
|---|---|---|---|
| POST | `/roadmap/generate` | Yes | Generate a personalized 4-week AI learning roadmap |
| GET | `/roadmap` | Yes | List all user's roadmaps |
| GET | `/roadmap/{roadmap_id}` | Yes | Get a specific roadmap by UUID |
| PATCH | `/roadmap/{roadmap_id}/progress` | Yes | Update roadmap progress (0–100%) |
| DELETE | `/roadmap/{roadmap_id}` | Yes | Delete a roadmap by UUID |

### 4.6 AI Career Copilot — `/api/v1/chat`

| Method | Endpoint | Auth Required | Description |
|---|---|---|---|
| POST | `/chat/send` | Yes | Send a message; returns AI response with career context |
| GET | `/chat/history` | Yes | Get full chat history |
| GET | `/chat/context` | Yes | Get copilot context summary (resume, role, scores) |
| DELETE | `/chat/history` | Yes | Clear all chat history |

### 4.7 Analytics — `/api/v1/analytics`

| Method | Endpoint | Auth Required | Description |
|---|---|---|---|
| GET | `/analytics/summary` | Yes | Get weighted placement readiness analytics summary |

### 4.8 Dashboard — `/api/v1/dashboard`

| Method | Endpoint | Auth Required | Description |
|---|---|---|---|
| GET | `/dashboard/summary` | Yes | Get aggregated dashboard metrics + recent activity feed |

### 4.9 Utility Endpoints

| Method | Endpoint | Auth Required | Description |
|---|---|---|---|
| GET | `/health` | No | Health check — returns `{"status":"healthy"}` |
| GET | `/` | No | Redirects to `/docs` |

---

## 5. Authentication & Authorization Mechanism

### Implementation (Confirmed from `auth_middleware.py`, `core/security.py`, `schemas/auth.py`)

**Algorithm:** HS256 JWT  
**Token Lifetime:** 30 minutes (configurable via `ACCESS_TOKEN_EXPIRE_MINUTES`)  
**Transport:** `Authorization: Bearer <token>` header  
**Storage (Frontend):** `localStorage` key `access_token` + Zustand persisted store key `careerpilot-auth`

### Validation Steps (Confirmed from `get_current_user` dependency)

1. Check `Authorization` header presence → 401 if missing
2. Check Bearer token is non-empty → 401 if empty
3. Decode JWT with `SECRET_KEY` and `HS256` algorithm
4. Handle `ExpiredSignatureError` → 401
5. Handle `JWTError` (bad signature/malformed) → 401
6. Validate `sub` claim exists → 401
7. Validate `sub` is a valid UUID → 401
8. Lookup user in database by UUID → 401 if not found
9. Check `user.is_active == True` → 401 if inactive

### Error Responses

All auth failures return:
```json
{
  "detail": "Authentication required. Please log in."
}
```
With `WWW-Authenticate: Bearer` header.

---

## 6. Database Models (Confirmed from `models/`)

### 6.1 User (`users` table)

| Column | Type | Constraints | Notes |
|---|---|---|---|
| `id` | UUID | PK, indexed | Auto-generated uuid4 |
| `email` | String(255) | UNIQUE, NOT NULL, indexed | |
| `hashed_password` | String | NOT NULL | bcrypt hash |
| `full_name` | String(255) | nullable | |
| `college` | String(255) | nullable | |
| `branch` | String(100) | nullable | |
| `graduation_year` | Integer | nullable | |
| `avatar_url` | String | nullable | |
| `is_active` | Boolean | default=True | |
| `created_at` | DateTime(tz) | server_default=now() | |
| `updated_at` | DateTime(tz) | server_default=now(), onupdate=now() | |

### 6.2 ResumeAnalysis (`resume_analyses` table)

| Column | Type | Constraints |
|---|---|---|
| `id` | UUID | PK |
| `user_id` | UUID | FK → users.id CASCADE DELETE |
| `filename` | String(255) | NOT NULL |
| `display_name` | String(255) | nullable |
| `is_active` | Boolean | default=False |
| `file_size` | Integer | nullable |
| `extracted_text` | Text | nullable |
| `ats_score` | Integer | nullable (0-100) |
| `skills_detected` | JSON | default=[] |
| `missing_keywords` | JSON | default=[] |
| `strengths` | JSON | default=[] |
| `weaknesses` | JSON | default=[] |
| `suggestions` | JSON | default=[] |
| `raw_gemini_response` | Text | nullable |
| `created_at` | DateTime(tz) | server_default |
| `updated_at` | DateTime(tz) | server_default, onupdate |

### 6.3 JobDescription (`job_descriptions` table)

| Column | Type | Constraints |
|---|---|---|
| `id` | UUID | PK |
| `user_id` | UUID | FK → users.id CASCADE DELETE |
| `title` | String(255) | NOT NULL |
| `company_name` | String(255) | nullable |
| `raw_text` | Text | NOT NULL |
| `extracted_skills` | JSON | default=[] |
| `required_experience` | String(255) | nullable |
| `keywords` | JSON | default=[] |
| `created_at` | DateTime(tz) | |

### 6.4 JobMatch (`job_matches` table)

| Column | Type | Constraints |
|---|---|---|
| `id` | UUID | PK |
| `user_id` | UUID | FK → users.id CASCADE |
| `resume_id` | UUID | FK → resume_analyses.id CASCADE |
| `jd_id` | UUID | FK → job_descriptions.id SET NULL, nullable |
| `match_score` | Integer | NOT NULL (0-100) |
| `matching_skills` | JSON | default=[] |
| `missing_skills` | JSON | default=[] |
| `fit_summary` | Text | nullable |
| `recommendations` | JSON | default=[] |
| `created_at` | DateTime(tz) | |

### 6.5 InterviewSession (from schema inspection)

| Field | Type | Notes |
|---|---|---|
| `id` | UUID | PK |
| `user_id` | UUID | FK → users |
| `role` | String | Job role for the interview |
| `company_name` | String | nullable, default "Target Company" |
| `questions` | JSON | List of InterviewQuestion objects (5 per session) |
| `answers_and_feedback` | JSON | List of QuestionFeedback objects |
| `overall_score` | Integer | nullable (0-100) |
| `hr_score` | Integer | nullable |
| `technical_score` | Integer | nullable |
| `dsa_score` | Integer | nullable |
| `strengths` | JSON | List of strings |
| `weaknesses` | JSON | List of strings |
| `recommended_topics` | JSON | List of strings |
| `status` | String | "pending" / "in_progress" / "completed" |
| `created_at` | DateTime(tz) | |

### 6.6 LearningRoadmap (from schema inspection)

| Field | Type | Notes |
|---|---|---|
| `id` | UUID | PK |
| `user_id` | UUID | FK |
| `target_role` | String | Min 2, Max 255 chars |
| `resume_id` | UUID | nullable |
| `job_match_id` | UUID | nullable |
| `current_skills` | JSON | List |
| `missing_skills` | JSON | List |
| `weekly_plan` | JSON | List of WeeklyPlanItem (4 weeks) |
| `recommended_courses` | JSON | |
| `learning_resources` | JSON | |
| `practice_projects` | JSON | |
| `estimated_completion_time` | String | default "4 Weeks (10-12 hrs/week)" |
| `progress_percentage` | Integer | 0-100 |
| `status` | String | "active"/"completed"/"archived" |
| `created_at` / `updated_at` | DateTime | |

### 6.7 ChatMessage (from schema inspection)

| Field | Type | Notes |
|---|---|---|
| `id` | UUID | PK |
| `user_id` | UUID | FK |
| `sender` | String | "user" or "assistant" |
| `message` | String | Min 1, Max 4000 chars |
| `category` | String | nullable, default "general" |
| `created_at` | DateTime | |

---

## 7. Input Validation Rules (Confirmed from Pydantic Schemas)

### Registration (`RegisterRequest`)

| Field | Rule |
|---|---|
| `email` | Valid email format (EmailStr) |
| `password` | Min 8 characters |
| `full_name` | Min 2, Max 255 characters |
| `college` | Optional, Max 255 chars |
| `branch` | Optional, Max 100 chars |
| `graduation_year` | Optional, integer ≥ 2020, ≤ 2035 |

**Frontend Zod additionally validates:**
- Password: must contain ≥1 uppercase letter and ≥1 digit
- These are frontend-only rules not enforced by the backend schema

### Profile Update (`ProfileUpdateRequest`)

| Field | Rule |
|---|---|
| `full_name` | Optional, Min 2, Max 255 |
| `college` | Optional, Max 255 |
| `branch` | Optional, Max 100 |
| `graduation_year` | Optional, ≥ 2020, ≤ 2035 |
| `avatar_url` | Optional, no length constraint |

### Resume Rename (`ResumeRenameRequest`)

| Field | Rule |
|---|---|
| `display_name` | Required, Min 1, Max 255 chars |

### Job Description Parse (`JDParseRequest`)

| Field | Rule |
|---|---|
| `title` | Required, Min 2, Max 255 chars |
| `company_name` | Optional, Max 255 chars, default "Target Company" |
| `raw_text` | Required, Min 20 chars |

### Interview Generate (`InterviewGenerateRequest`)

| Field | Rule |
|---|---|
| `role` | Required, Min 2, Max 255 chars |
| `company_name` | Optional, Max 255 chars |
| `resume_id` | Optional UUID |
| `jd_id` | Optional UUID |

### Chat Message (`ChatMessageCreate`)

| Field | Rule |
|---|---|
| `message` | Required, Min 1, Max 4000 chars |
| `category` | Optional, default "general" |

### Roadmap Generate (`RoadmapGenerateRequest`)

| Field | Rule |
|---|---|
| `target_role` | Required, Min 2, Max 255 chars |
| `resume_id` | Optional UUID |
| `job_match_id` | Optional UUID |

### Roadmap Progress Update (`RoadmapProgressUpdate`)

| Field | Rule |
|---|---|
| `progress_percentage` | Required integer, ≥ 0, ≤ 100 |
| `status` | Optional string |

---

## 8. Frontend Architecture & API Communication

### Auth State Management

- **Zustand store** (`authStore.ts`) persists `user`, `token`, `isAuthenticated` to `localStorage` key `careerpilot-auth`.
- On login/register, token is additionally stored at `localStorage.access_token` for Axios interceptor use.
- On logout: `localStorage.removeItem('access_token')` + Zustand state cleared + React Query cache cleared.

### Route Guards

- **`AuthGuard`**: Wraps protected routes; redirects unauthenticated users to `/login`.
- **`GuestGuard`**: Wraps `/login` and `/register`; redirects authenticated users to `/dashboard`.

### Application Routes (Confirmed from `App.tsx`)

| Path | Component | Guard |
|---|---|---|
| `/login` | LoginPage | GuestGuard |
| `/register` | RegisterPage | GuestGuard |
| `/dashboard` | DashboardPage | AuthGuard |
| `/resume` | ResumePage | AuthGuard |
| `/company-match` | JobMatchPage | AuthGuard |
| `/interview` | InterviewPage | AuthGuard |
| `/roadmap` | RoadmapPage | AuthGuard |
| `/chat` | ChatbotPage | AuthGuard |
| `/analytics` | AnalyticsPage | AuthGuard |
| `/profile` | ProfilePage | AuthGuard |
| `*` (catch-all) | Redirect → /dashboard | — |

### API Error Handling (Confirmed from `lib/apiError.ts`)

The shared `getApiErrorMessage()` function handles:
- Status 401 → "Session expired. Please log in again."
- Status 413 → "File exceeds the 5 MB maximum size."
- Status 403 (no detail) → "You do not have permission…"
- 422 validation error arrays → extracts field + message
- Plain string `detail` → returned as-is
- Object `detail` with `msg`/`message` key → extracted

---

## 9. Environment Variables (Structure Only — No Values)

### Backend (`.env` / `backend/.env`)

| Variable | Purpose | Required |
|---|---|---|
| `DATABASE_URL` | SQLite or PostgreSQL connection string | Yes |
| `SECRET_KEY` | JWT signing secret (min 32 chars) | Yes |
| `ALGORITHM` | JWT algorithm (default: HS256) | No |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Token TTL (default: 30) | No |
| `OPENROUTER_API_KEY` | AI API key for OpenRouter | For AI features |
| `OPENROUTER_BASE_URL` | OpenRouter API base URL | No |
| `OPENROUTER_MODEL` | AI model identifier | No |
| `DEBUG` | Debug mode flag | No |
| `CORS_ORIGINS` | JSON list of allowed CORS origins | No |

### Frontend (Vite env convention)

Frontend uses Axios with the backend base URL — typically configured via Vite proxy or a `VITE_API_URL` env variable.

---

## 10. Security Headers (Confirmed from `main.py`)

The backend applies the following security headers on every response:

| Header | Value |
|---|---|
| `X-Frame-Options` | `DENY` |
| `X-Content-Type-Options` | `nosniff` |
| `X-XSS-Protection` | `1; mode=block` |
| `Referrer-Policy` | `strict-origin-when-cross-origin` |
| `Strict-Transport-Security` | `max-age=31536000; includeSubDomains` |

### CORS Policy (Confirmed from `main.py`)

Allowed origins:
- `http://localhost:5173`
- `http://localhost:5174`
- `http://127.0.0.1:5173`
- `http://127.0.0.1:5174`
- `https://ai-co.onrender.com`
- `https://ai-co-1.onrender.com`
- Regex: `https?://(localhost|127.0.0.1|.*\.onrender\.com)(:\d+)?`

---

## 11. Existing Test Coverage

**Finding:** No application-level test files exist in the repository.

- Searched recursively for `*.test.*`, `conftest.py`, `pytest.ini`, `setup.cfg` patterns.
- Only test files found are inside `frontend/node_modules/` (third-party library tests from `zod`, `goober`, `fraction.js`) — these are not part of the application.
- **No existing pytest suite**, no Vitest/Jest configuration, no Playwright or Cypress configuration.
- **Conclusion:** This project has zero existing automated test coverage. All testing deliverables are net-new.

---

## 12. Application Modules Summary

| # | Module | Frontend Route | Backend Prefix | Status |
|---|---|---|---|---|
| 1 | User Authentication | `/login`, `/register` | `/api/v1/auth` | ✅ Fully implemented |
| 2 | Dashboard | `/dashboard` | `/api/v1/dashboard` | ✅ Fully implemented |
| 3 | Resume Analyzer | `/resume` | `/api/v1/resume` | ✅ Fully implemented |
| 4 | Company Match | `/company-match` | `/api/v1/jd`, `/api/v1/match` | ✅ Fully implemented |
| 5 | Mock Interview | `/interview` | `/api/v1/interview` | ✅ Fully implemented |
| 6 | Learning Roadmap | `/roadmap` | `/api/v1/roadmap` | ✅ Fully implemented |
| 7 | AI Career Copilot | `/chat` | `/api/v1/chat` | ✅ Fully implemented |
| 8 | Analytics | `/analytics` | `/api/v1/analytics` | ✅ Fully implemented |
| 9 | User Profile | `/profile` | `/api/v1/auth/profile` | ✅ Fully implemented |
| 10 | Logout | (button in nav) | No endpoint (client-side) | ✅ Client-side only |

---

## 13. Key Testing Observations & Risks

### Observations
1. **No backend test suite exists** — 0% automated coverage baseline.
2. **AI-dependent endpoints** — Resume upload, JD parse, match analyze, interview generate, interview feedback, roadmap generate, chat send — all call OpenRouter AI. These require a valid `OPENROUTER_API_KEY` to test end-to-end.
3. **Dynamic migration** — `main.py` runs inline `ALTER TABLE` on startup instead of pure Alembic migrations, which is a testable code smell.
4. **Logout is client-only** — No server-side token invalidation. JWT remains valid until expiry even after logout. This is a security concern worth documenting.
5. **Frontend Zod vs Backend Pydantic divergence** — Frontend enforces uppercase + digit in password; backend only enforces min 8 chars. A user can bypass frontend and register with a weak password via direct API call.
6. **No rate limiting** detected on login or register endpoints — potential brute-force risk.
7. **Resume file type** — The backend description says "PDF only (max 5 MB)" but the enforcement mechanism is in `resume_service.py` (not inspected in full); testing should verify actual rejection of non-PDF files.

### Test Environment Requirements
- Local backend running: `uvicorn main:app --reload` from `backend/`
- Local frontend running: `npm run dev` from `frontend/`
- Backend URL: `http://localhost:8000`
- Frontend URL: `http://localhost:5173`
- Dedicated test accounts (do not use production accounts)
- A dummy PDF file for resume upload testing
- `OPENROUTER_API_KEY` set for AI endpoint tests (or mock where possible)

---

## 14. Files Created / Modified in Phase 1

| File | Action | Notes |
|---|---|---|
| `Software-Testing-Portfolio/PROJECT_ANALYSIS.md` | Created | This document |
| `Software-Testing-Portfolio/` (directory tree) | Created | All subdirectories |

**No existing application source files were read-write accessed or modified.**

---

*End of Phase 1 — Project Analysis*  
*Awaiting approval to proceed to Phase 2: Testing Documentation*
