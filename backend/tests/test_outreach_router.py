import json
import pytest
from unittest.mock import AsyncMock, patch
from httpx import AsyncClient, ASGITransport

from tests.conftest import make_session_token


SAMPLE_PSYCHOLOGY = {
    "personality_type": "Driven Builder",
    "communication_style": "Direct",
    "biggest_accomplishments": ["Founded Acme"],
    "recent_interests": ["AI"],
    "engagement_triggers": ["impact"],
    "likely_to_ignore": ["sales pitches"],
    "human_side": "Loves hiking",
    "summary": "High-agency operator",
}

SAMPLE_SENDER_CONTEXT = {
    "strengths_to_lead_with": ["deep technical background"],
    "common_ground": ["both in B2B SaaS"],
    "conversation_starters": ["saw your post on AI"],
    "what_to_avoid": ["being vague"],
}

SAMPLE_MESSAGES = [
    {
        "id": "1",
        "angle": "curiosity",
        "angle_label": "Curiosity Hook",
        "subject_line": "Quick question",
        "body": "Hi Jane, curious about your work on X...",
        "psychological_reasoning": {
            "why_this_angle": "She values intellectual exchange",
            "technique_used": "Open loop",
            "risk_factors": "May ignore",
            "confidence": "high",
        },
    },
    {
        "id": "2",
        "angle": "common_ground",
        "angle_label": "Common Ground",
        "subject_line": None,
        "body": "We both...",
        "psychological_reasoning": {
            "why_this_angle": "Shared context",
            "technique_used": "Rapport",
            "risk_factors": "Low",
            "confidence": "medium",
        },
    },
    {
        "id": "3",
        "angle": "admiration_challenge",
        "angle_label": "Admiration + Challenge",
        "subject_line": None,
        "body": "Your work is impressive...",
        "psychological_reasoning": {
            "why_this_angle": "Ego + curiosity",
            "technique_used": "Compliment + challenge",
            "risk_factors": "Could feel flattery",
            "confidence": "low",
        },
    },
]

SAMPLE_PIPELINE_RESULT = {
    "target_profile": {
        "name": "Jane Smith",
        "headline": "CEO @ Acme",
        "avatar_url": None,
        "psychology": SAMPLE_PSYCHOLOGY,
    },
    "sender_context": SAMPLE_SENDER_CONTEXT,
    "messages": SAMPLE_MESSAGES,
    "meta": {
        "analysis_version": "1.0",
        "target_data_freshness": None,
        "processing_time_ms": 5000,
    },
}


@pytest.fixture
def token() -> str:
    return make_session_token()


@pytest.mark.asyncio
async def test_analyze_unauthenticated_returns_401():
    from main import app

    async with AsyncClient(
        transport=ASGITransport(app=app), base_url="http://test"
    ) as ac:
        resp = await ac.post(
            "/api/v1/analyze",
            json={"target_linkedin_url": "https://linkedin.com/in/jane"},
        )
    assert resp.status_code == 401


@pytest.mark.asyncio
async def test_analyze_invalid_url_returns_422(token):
    from main import app

    async with AsyncClient(
        transport=ASGITransport(app=app), base_url="http://test"
    ) as ac:
        resp = await ac.post(
            "/api/v1/analyze",
            json={"target_linkedin_url": "https://notlinkedin.com/in/jane"},
            cookies={"session_token": token},
        )
    assert resp.status_code == 422


@pytest.mark.asyncio
async def test_analyze_success_returns_200(token):
    from main import app

    with patch(
        "routers.outreach.run_analysis",
        new=AsyncMock(return_value=SAMPLE_PIPELINE_RESULT),
    ):
        async with AsyncClient(
            transport=ASGITransport(app=app), base_url="http://test"
        ) as ac:
            resp = await ac.post(
                "/api/v1/analyze",
                json={"target_linkedin_url": "https://linkedin.com/in/jane"},
                cookies={"session_token": token},
            )

    assert resp.status_code == 200
    data = resp.json()
    assert data["target_profile"]["name"] == "Jane Smith"
    assert len(data["messages"]) == 3
    assert "processing_time_ms" in data["meta"]


@pytest.mark.asyncio
async def test_analyze_profile_not_found_returns_404(token):
    from main import app
    from services.linkedin_service import ProfileNotFoundError

    with patch(
        "routers.outreach.run_analysis",
        new=AsyncMock(
            side_effect=ProfileNotFoundError("https://linkedin.com/in/ghost")
        ),
    ):
        async with AsyncClient(
            transport=ASGITransport(app=app), base_url="http://test"
        ) as ac:
            resp = await ac.post(
                "/api/v1/analyze",
                json={"target_linkedin_url": "https://linkedin.com/in/ghost"},
                cookies={"session_token": token},
            )

    assert resp.status_code == 404
    assert resp.json()["detail"]["error"] == "profile_not_found"


@pytest.mark.asyncio
async def test_analyze_rate_limit_returns_429(token):
    from main import app
    from services.linkedin_service import ProxycurlRateLimitError

    with patch(
        "routers.outreach.run_analysis",
        new=AsyncMock(side_effect=ProxycurlRateLimitError()),
    ):
        async with AsyncClient(
            transport=ASGITransport(app=app), base_url="http://test"
        ) as ac:
            resp = await ac.post(
                "/api/v1/analyze",
                json={"target_linkedin_url": "https://linkedin.com/in/jane"},
                cookies={"session_token": token},
            )

    assert resp.status_code == 429
    assert resp.json()["detail"]["error"] == "rate_limited"
