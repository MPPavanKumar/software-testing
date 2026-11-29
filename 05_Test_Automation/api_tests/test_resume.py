"""
test_resume.py — API tests for Resume Analyzer & Management endpoints.

Covers:
  POST   /api/v1/resume/upload
  GET    /api/v1/resume/analyses
  GET    /api/v1/resume/latest
  GET    /api/v1/resume/analyses/{id}
  PATCH  /api/v1/resume/{id}/rename
  PATCH  /api/v1/resume/{id}/set-active
  DELETE /api/v1/resume/analyses/{id}

Techniques: EP, BVA, Decision Table, State Transition
"""
import os
import io
import pytest
import requests

BASE_URL = os.getenv("TEST_BASE_URL", "http://localhost:8000")
API = f"{BASE_URL}/api/v1"


def _pdf_file(name="test_resume.pdf"):
    """Create a minimal in-memory PDF-like bytes object for upload testing."""
    # Minimal valid PDF header
    pdf_content = b"%PDF-1.4\n1 0 obj\n<< /Type /Catalog >>\nendobj\nxref\n0 1\n0000000000 65535 f \ntrailer\n<< /Size 1 /Root 1 0 R >>\nstartxref\n9\n%%EOF"
    return ("file", (name, io.BytesIO(pdf_content), "application/pdf"))


def _txt_file(name="resume.txt"):
    """Plain text file for rejection testing."""
    return ("file", (name, io.BytesIO(b"This is not a PDF"), "text/plain"))


class TestResumeUpload:
    """POST /api/v1/resume/upload"""

    def test_upload_without_auth_returns_401(self):
        """TC-018 / DT-03-R2: No token → 401."""
        resp = requests.post(f"{API}/resume/upload", files=[_pdf_file()])
        assert resp.status_code == 401

    def test_upload_no_file_returns_422(self, auth_headers):
        """DT-03-R3: No file provided → 422."""
        resp = requests.post(f"{API}/resume/upload", headers=auth_headers)
        assert resp.status_code == 422

    def test_upload_non_pdf_returns_422(self, auth_headers):
        """TC-017 / EP-05-I1 / DT-03-R4: Non-PDF file → 422."""
        resp = requests.post(
            f"{API}/resume/upload",
            headers=auth_headers,
            files=[_txt_file()],
        )
        # Backend should reject non-PDF; expect 422 or 400
        assert resp.status_code in (400, 422), f"Expected 400/422, got {resp.status_code}: {resp.text}"

    @pytest.mark.skipif(
        not os.getenv("OPENROUTER_API_KEY"),
        reason="OPENROUTER_API_KEY not set — AI endpoint skipped",
    )
    def test_upload_valid_pdf_returns_201(self, auth_headers):
        """TC-016 / EP-05-V1: Valid PDF → 201 + analysis."""
        resp = requests.post(
            f"{API}/resume/upload",
            headers=auth_headers,
            files=[_pdf_file()],
        )
        assert resp.status_code == 201
        data = resp.json()
        assert "analysis" in data
        assert "ats_score" in data["analysis"]


class TestResumeManagement:
    """GET/PATCH/DELETE resume endpoints."""

    def test_get_analyses_returns_200(self, auth_headers):
        """TC-019: List analyses returns 200 with list."""
        resp = requests.get(f"{API}/resume/analyses", headers=auth_headers)
        assert resp.status_code == 200
        assert isinstance(resp.json(), list)

    def test_get_analyses_without_auth_returns_401(self):
        """Auth required for resume list."""
        resp = requests.get(f"{API}/resume/analyses")
        assert resp.status_code == 401

    def test_get_latest_returns_200(self, auth_headers):
        """GET /resume/latest returns 200 (null or analysis)."""
        resp = requests.get(f"{API}/resume/latest", headers=auth_headers)
        assert resp.status_code == 200
        # May be null if no resumes uploaded
        assert resp.json() is None or isinstance(resp.json(), dict)

    def test_get_analysis_with_invalid_uuid_returns_422(self, auth_headers):
        """EP-12-I1: Non-UUID path param → 422."""
        resp = requests.get(f"{API}/resume/analyses/not-a-uuid", headers=auth_headers)
        assert resp.status_code == 422

    def test_get_analysis_with_nonexistent_uuid_returns_404(self, auth_headers):
        """EP-12-I3: Valid UUID format but non-existent → 404."""
        fake_id = "00000000-0000-0000-0000-000000000000"
        resp = requests.get(f"{API}/resume/analyses/{fake_id}", headers=auth_headers)
        assert resp.status_code == 404

    def test_rename_with_empty_name_returns_422(self, auth_headers):
        """TC-021 / BVA-07-01: Empty display_name → 422."""
        fake_id = "00000000-0000-0000-0000-000000000000"
        resp = requests.patch(
            f"{API}/resume/{fake_id}/rename",
            json={"display_name": ""},
            headers=auth_headers,
        )
        assert resp.status_code == 422

    def test_set_active_on_nonexistent_resume_returns_404(self, auth_headers):
        """SET-ACTIVE on non-existent resume."""
        fake_id = "00000000-0000-0000-0000-000000000000"
        resp = requests.patch(
            f"{API}/resume/{fake_id}/set-active",
            headers=auth_headers,
        )
        assert resp.status_code == 404

    def test_delete_nonexistent_resume_returns_404(self, auth_headers):
        """DELETE on non-existent resume."""
        fake_id = "00000000-0000-0000-0000-000000000000"
        resp = requests.delete(
            f"{API}/resume/analyses/{fake_id}",
            headers=auth_headers,
        )
        assert resp.status_code == 404
