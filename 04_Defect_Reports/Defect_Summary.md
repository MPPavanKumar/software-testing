# Defect Summary Report
## CareerPilot AI — Software Testing Portfolio

**Document ID:** DEF-CPAI-001  
**Version:** 1.0  
**Date:** 2026-11-29  
**Author:** Software Testing Team  

---

## Important Notice

> Defects in this report are identified through **static analysis of source code** (Phase 1 — repository inspection) rather than live test execution. Each defect is **based on actual code evidence** found in the inspected source files. No defects have been fabricated.
>
> Defects found during live execution (after running test scripts) must be appended to this document with actual reproduction steps and screenshots.

---

## Defect Register

### DEF-001 — No Server-Side Token Invalidation on Logout

| Field | Detail |
|---|---|
| **Defect ID** | DEF-001 |
| **Title** | JWT tokens remain valid after client-side logout |
| **Module** | Authentication / Logout |
| **Severity** | Medium |
| **Priority** | P2 |
| **Status** | Open |
| **Reported On** | 2026-11-29 |

**Description:**  
The application implements logout entirely on the client side. The `logout()` function in `authStore.ts` removes the token from `localStorage` and clears the Zustand state, but no `/auth/logout` endpoint exists on the backend. This means the JWT remains cryptographically valid until its natural expiry (30 minutes).

**Evidence (from source):**  
`frontend/src/store/authStore.ts`:
```typescript
logout: () => {
  localStorage.removeItem('access_token')
  set({ user: null, token: null, isAuthenticated: false })
}
```
No corresponding backend route in `backend/routers/auth.py`.

**Steps to Reproduce:**
1. Register and log in to obtain a JWT.
2. Copy the token value from `localStorage.access_token`.
3. Click the logout button in the UI.
4. Use the copied token to call `GET /api/v1/auth/me`.
5. Observe that the API still returns HTTP 200 with the user's data.

**Expected Result:** After logout, the token should be invalidated server-side and return HTTP 401.  
**Actual Result:** Token continues to work for up to 30 minutes post-logout.

**Recommendation:** Implement a token blacklist (using Redis or DB-stored revoked tokens) or switch to shorter-lived tokens with refresh token rotation.

---

### DEF-002 — Password Validation Gap: Frontend vs Backend

| Field | Detail |
|---|---|
| **Defect ID** | DEF-002 |
| **Title** | Backend accepts passwords without uppercase or digit, bypassing frontend rules |
| **Module** | Authentication — Registration |
| **Severity** | Low |
| **Priority** | P3 |
| **Status** | Open |
| **Reported On** | 2026-11-29 |

**Description:**  
The frontend Zod schema enforces uppercase and digit requirements on passwords:
```typescript
// frontend/src/lib/validations/auth.ts
password: z.string()
  .min(8, '...')
  .regex(/[A-Z]/, 'Must contain at least one uppercase letter')
  .regex(/[0-9]/, 'Must contain at least one number'),
```
However, the backend Pydantic schema only enforces `min_length=8`:
```python
# backend/schemas/auth.py
password: str = Field(min_length=8, description="Minimum 8 characters")
```
A user can bypass the frontend by directly calling `POST /api/v1/auth/register` with a password like `"aaaaaaaa"` (all lowercase, no digits) and successfully create an account.

**Steps to Reproduce:**
1. Send `POST /api/v1/auth/register` directly via curl/Postman.
2. Use `{"email":"weak@test.com","password":"aaaaaaaa","full_name":"Test"}`.
3. Observe HTTP 201 is returned.

**Expected Result:** Backend should enforce same password complexity rules.  
**Actual Result:** Backend accepts any 8+ character string.

**Recommendation:** Add `@validator` or `@field_validator` in Pydantic schema to enforce password complexity on the backend.

---

### DEF-003 — No Rate Limiting on Authentication Endpoints

| Field | Detail |
|---|---|
| **Defect ID** | DEF-003 |
| **Title** | No rate limiting on /auth/login and /auth/register enables brute-force attacks |
| **Module** | Authentication |
| **Severity** | Medium |
| **Priority** | P2 |
| **Status** | Open |
| **Reported On** | 2026-11-29 |

**Description:**  
The `/api/v1/auth/login` and `/api/v1/auth/register` endpoints have no rate limiting mechanism. An attacker can send unlimited login attempts without being throttled, enabling brute-force password attacks.

**Evidence (from source):**  
`backend/main.py` — No rate-limiting middleware imported or configured. No `slowapi`, `fastapi-limiter`, or similar library in `requirements.txt`.

**Expected Result:** After N failed login attempts (e.g., 5), the endpoint should return HTTP 429 Too Many Requests.  
**Actual Result:** Unlimited attempts accepted.

**Recommendation:** Integrate `slowapi` or `fastapi-limiter` to apply per-IP rate limiting on auth endpoints.

---

### DEF-004 — Inline ALTER TABLE Migrations in Application Code

| Field | Detail |
|---|---|
| **Defect ID** | DEF-004 |
| **Title** | Dynamic schema migrations executed in app startup instead of Alembic |
| **Module** | Backend — Application Startup |
| **Severity** | Low |
| **Priority** | P3 |
| **Status** | Open |
| **Reported On** | 2026-11-29 |

**Description:**  
The `lifespan` function in `backend/main.py` executes `ALTER TABLE resume_analyses ADD COLUMN` statements directly at startup for three columns (`display_name`, `is_active`, `updated_at`). This pattern is fragile and bypasses the Alembic migration system.

**Evidence (from source):**
```python
# backend/main.py
if "display_name" not in existing_cols:
    await conn.execute(text("ALTER TABLE resume_analyses ADD COLUMN display_name VARCHAR(255)"))
```

**Expected Result:** Schema changes should be managed exclusively through Alembic migration files.  
**Actual Result:** Schema columns are added via inline SQL on every startup.

**Recommendation:** Create proper Alembic migration scripts for these columns and remove inline ALTER TABLE statements.

---


### DEF-005 — User Profile Page is Read-Only (Missing Edit UI)

| Field | Detail |
|---|---|
| **Defect ID** | DEF-005 |
| **Title** | User Profile page has no edit form despite backend API and frontend hook existing |
| **Module** | User Profile |
| **Severity** | Medium |
| **Priority** | P2 |
| **Status** | Open |
| **Reported On** | 2026-11-29 |

**Description:**  
The backend exposes `PUT /api/v1/auth/profile` (`backend/routers/auth.py`) and the frontend defines `useUpdateProfile()` (`frontend/src/hooks/useAuth.ts`) and `profileUpdateSchema` (`frontend/src/lib/validations/auth.ts`). However, `frontend/src/pages/ProfilePage.tsx` only renders static read-only Academic Details with no edit form or save button.

**Steps to Reproduce:**
1. Log in and navigate to `/profile`.
2. Inspect the page for any input fields or "Edit Profile" button.

**Expected Result:** Users should be able to edit and save `full_name`, `college`, `branch`, and `graduation_year` from the UI.  
**Actual Result:** Only static read-only text is displayed.

**Recommendation:** Wire `useUpdateProfile()` and `profileUpdateSchema` into an editable form on `ProfilePage.tsx`.

---

## Defect Summary Table

| Defect ID | Title | Module | Severity | Priority | Status |
|---|---|---|---|---|---|
| DEF-001 | No server-side logout token invalidation | Auth/Logout | Medium | P2 | Open |
| DEF-002 | Password validation gap: frontend vs backend | Auth/Register | Low | P3 | Open |
| DEF-003 | No rate limiting on auth endpoints | Auth | Medium | P2 | Open |
| DEF-004 | Inline ALTER TABLE in startup code | Backend Core | Low | P3 | Open |
| DEF-005 | User Profile page is read-only (no edit UI) | User Profile | Medium | P2 | Open |

---

## Defect Metrics

| Metric | Count |
|---|---|
| Total Defects Found | 5 |
| Critical Severity | 0 |
| High Severity | 0 |
| Medium Severity | 3 |
| Low Severity | 2 |
| Open | 5 |
| Fixed | 0 |
| Closed | 0 |

---

*Update this document as new defects are discovered during live test execution.*

