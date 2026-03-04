import pytest
from unittest.mock import AsyncMock, patch, MagicMock
from services.linkedin_service import (
    _normalize_profile,
    _get_current_role,
    _format_experiences,
    _format_education,
    _format_activities,
    _format_recommendations,
    _extract_skills,
    _extract_volunteer,
    _format_date_range,
    ProfileNotFoundError,
    fetch_linkedin_profile,
)


class TestGetCurrentRole:
    def test_returns_current_ongoing_role(self):
        experiences = [
            {"title": "CEO", "companyName": "Acme", "end": None},
            {"title": "CTO", "companyName": "Old Co", "end": {"year": 2020}},
        ]
        role = _get_current_role(experiences)
        assert role["title"] == "CEO"
        assert role["company"] == "Acme"

    def test_falls_back_to_first_if_all_ended(self):
        experiences = [
            {"title": "VP", "companyName": "Corp", "end": {"year": 2022}},
        ]
        role = _get_current_role(experiences)
        assert role["title"] == "VP"

    def test_empty_experiences_returns_empty(self):
        role = _get_current_role([])
        assert role == {"title": "", "company": ""}

    def test_uses_company_fallback_key(self):
        experiences = [{"title": "Eng", "company": "TechCo", "end": None}]
        role = _get_current_role(experiences)
        assert role["company"] == "TechCo"


class TestExtractSkills:
    def test_string_skills(self):
        result = _extract_skills(["Python", "FastAPI"])
        assert result == ["Python", "FastAPI"]

    def test_dict_skills_with_name(self):
        result = _extract_skills([{"name": "Python"}, {"name": "React"}])
        assert result == ["Python", "React"]

    def test_empty_skills_filtered(self):
        result = _extract_skills([{"name": ""}, {"other": "x"}])
        assert result == []

    def test_mixed_empty_and_valid(self):
        result = _extract_skills(["Python", "", {"name": "Go"}])
        assert result == ["Python", "Go"]


class TestFormatDateRange:
    def test_dict_start_and_end(self):
        result = _format_date_range({"month": 1, "year": 2020}, {"month": 6, "year": 2022})
        assert "2020" in result
        assert "2022" in result

    def test_no_end_shows_present(self):
        result = _format_date_range({"year": 2021}, None)
        assert "Present" in result

    def test_no_start_returns_empty(self):
        result = _format_date_range(None, None)
        assert result == ""

    def test_string_dates(self):
        result = _format_date_range("Jan 2020", "Dec 2022")
        assert "Jan 2020" in result


class TestNormalizeProfile:
    def _raw(self, **kwargs):
        base = {
            "firstName": "John",
            "lastName": "Doe",
            "headline": "Founder",
            "summary": "Building stuff",
            "city": "SF",
            "positions": [],
            "educations": [],
            "skills": [],
        }
        base.update(kwargs)
        return base

    def test_name_assembled_from_first_last(self):
        profile = _normalize_profile(self._raw())
        assert profile["name"] == "John Doe"

    def test_falls_back_to_fullName(self):
        raw = self._raw(firstName="", lastName="", fullName="Jane Smith")
        profile = _normalize_profile(raw)
        assert profile["name"] == "Jane Smith"

    def test_headline_passed_through(self):
        profile = _normalize_profile(self._raw(headline="CEO"))
        assert profile["headline"] == "CEO"

    def test_summary_uses_about_fallback(self):
        raw = self._raw(summary=None, about="About me text")
        profile = _normalize_profile(raw)
        assert profile["summary"] == "About me text"

    def test_location_uses_location_fallback(self):
        raw = self._raw(city=None, location="New York")
        profile = _normalize_profile(raw)
        assert profile["location"] == "New York"


class TestExtractVolunteer:
    def test_extracts_cause(self):
        result = _extract_volunteer([{"cause": "Education"}, {"cause": "Health"}])
        assert result == ["Education", "Health"]

    def test_falls_back_to_role(self):
        result = _extract_volunteer([{"role": "Mentor"}])
        assert result == ["Mentor"]

    def test_empty_list(self):
        assert _extract_volunteer([]) == []


class TestProfileNotFoundError:
    def test_to_dict(self):
        err = ProfileNotFoundError("https://linkedin.com/in/ghost")
        d = err.to_dict()
        assert d["error"] == "profile_not_found"
        assert "message" in d


@pytest.mark.asyncio
async def test_fetch_linkedin_profile_raises_when_no_result():
    with patch(
        "services.linkedin_service._run_apify_actor",
        return_value=None,
    ):
        with pytest.raises(ProfileNotFoundError):
            await fetch_linkedin_profile("https://linkedin.com/in/ghost")


@pytest.mark.asyncio
async def test_fetch_linkedin_profile_returns_normalized():
    raw = {
        "firstName": "Jane",
        "lastName": "Smith",
        "headline": "CEO",
        "positions": [],
        "educations": [],
        "skills": [],
    }
    with patch(
        "services.linkedin_service._run_apify_actor",
        return_value=raw,
    ):
        profile = await fetch_linkedin_profile("https://linkedin.com/in/jane")
    assert profile["name"] == "Jane Smith"
    assert profile["headline"] == "CEO"
