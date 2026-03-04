import os
import asyncio
from typing import Any
from apify_client import ApifyClient

APIFY_TOKEN = os.getenv("APIFY_API_TOKEN", "")
# Most reliable public LinkedIn profile scraper on Apify
ACTOR_ID = "2SyF0bVxmgGr8IVCZ"  # anchor/linkedin-profile-scraper


class ProfileNotFoundError(Exception):
    def __init__(self, url: str):
        self.url = url
        super().__init__(f"LinkedIn profile not found: {url}")

    def to_dict(self) -> dict:
        return {
            "error": "profile_not_found",
            "message": "Could not fetch LinkedIn profile. The URL may be incorrect or the profile private.",
        }


class ProxycurlRateLimitError(Exception):
    def to_dict(self) -> dict:
        return {
            "error": "rate_limited",
            "message": "LinkedIn data service rate limit reached. Try again shortly.",
        }


async def fetch_linkedin_profile(linkedin_url: str) -> dict[str, Any]:
    """Fetch and normalize a LinkedIn profile via Apify."""
    # Apify client is synchronous — run in a thread to avoid blocking the event loop
    raw = await asyncio.to_thread(_run_apify_actor, linkedin_url)

    if not raw:
        raise ProfileNotFoundError(linkedin_url)

    return _normalize_profile(raw)


def _run_apify_actor(linkedin_url: str) -> dict | None:
    """Synchronous Apify call — called via asyncio.to_thread."""
    client = ApifyClient(token=APIFY_TOKEN)
    run = client.actor(ACTOR_ID).call(
        run_input={"profileUrls": [linkedin_url]},
        timeout_secs=90,
    )
    items = client.dataset(run["defaultDatasetId"]).list_items()
    if not items.items:
        return None
    return items.items[0]


def _normalize_profile(raw: dict) -> dict:
    """Map Apify output fields to our standard profile shape."""
    first = raw.get("firstName") or raw.get("first_name", "")
    last = raw.get("lastName") or raw.get("last_name", "")
    name = f"{first} {last}".strip() or raw.get("fullName", "")

    # Experiences: Apify uses 'positions' or 'experiences'
    experiences = raw.get("positions", raw.get("experiences", []))
    educations = raw.get("educations", raw.get("education", []))
    skills_raw = raw.get("skills", [])

    return {
        "name": name,
        "headline": raw.get("headline"),
        "summary": raw.get("summary") or raw.get("about"),
        "location": raw.get("city") or raw.get("location"),
        "current_role": _get_current_role(experiences),
        "experiences": _format_experiences(experiences[:5]),
        "education": _format_education(educations[:3]),
        "skills": _extract_skills(skills_raw[:20]),
        "recent_posts": _format_activities(raw.get("activities", [])[:10]),
        "recommendations": _format_recommendations(raw.get("recommendations", [])[:3]),
        "volunteer": _extract_volunteer(raw.get("volunteerExperiences", [])),
        "avatar_url": raw.get("profilePicture") or raw.get("profilePictureUrl"),
        "last_updated": raw.get("scrapedAt"),
    }


def _get_current_role(experiences: list) -> dict:
    for exp in experiences:
        end = exp.get("end") or exp.get("ends_at") or exp.get("endDate")
        if not end:
            return {
                "title": exp.get("title", ""),
                "company": exp.get("companyName") or exp.get("company", ""),
            }
    if experiences:
        return {
            "title": experiences[0].get("title", ""),
            "company": experiences[0].get("companyName") or experiences[0].get("company", ""),
        }
    return {"title": "", "company": ""}


def _format_experiences(experiences: list) -> list[dict]:
    result = []
    for e in experiences:
        desc = e.get("description", "") or ""
        result.append({
            "title": e.get("title"),
            "company": e.get("companyName") or e.get("company"),
            "description": desc[:300],
            "duration": _format_date_range(
                e.get("start") or e.get("starts_at"),
                e.get("end") or e.get("ends_at"),
            ),
        })
    return result


def _format_education(educations: list) -> list[dict]:
    return [
        {
            "school": e.get("schoolName") or e.get("school"),
            "degree": e.get("degreeName") or e.get("degree_name"),
            "field": e.get("fieldOfStudy") or e.get("field_of_study"),
        }
        for e in educations
    ]


def _format_activities(activities: list) -> list[dict]:
    return [
        {
            "title": a.get("title") or a.get("text"),
            "activity_status": a.get("activityStatus") or a.get("type"),
        }
        for a in activities
    ]


def _format_recommendations(recommendations: list) -> list[dict]:
    return [
        {
            "recommender": (
                rec.get("recommenderName")
                or rec.get("recommender_name")
                or rec.get("authorFullName")
            ),
            "text": (rec.get("text") or rec.get("description") or "")[:400],
        }
        for rec in recommendations
    ]


def _extract_skills(skills_raw: list) -> list[str]:
    result = []
    for s in skills_raw:
        if isinstance(s, str):
            result.append(s)
        elif isinstance(s, dict):
            result.append(s.get("name") or s.get("skill") or "")
    return [s for s in result if s]


def _extract_volunteer(volunteer_raw: list) -> list[str]:
    causes = []
    for v in volunteer_raw:
        cause = v.get("cause") or v.get("role") or v.get("organization")
        if cause:
            causes.append(cause)
    return causes


def _format_date_range(start: Any, end: Any) -> str:
    def fmt(d: Any) -> str:
        if not d:
            return ""
        if isinstance(d, dict):
            return f"{d.get('month', '')}/{d.get('year', '')}".strip("/")
        return str(d)

    start_str = fmt(start)
    end_str = fmt(end) if end else "Present"
    if not start_str:
        return ""
    return f"{start_str} – {end_str}"
