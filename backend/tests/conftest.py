import os
import pytest
from jose import jwt
from httpx import AsyncClient, ASGITransport

os.environ.setdefault("JWT_SECRET", "test-secret")
os.environ.setdefault("APIFY_API_TOKEN", "fake-token")
os.environ.setdefault("ANTHROPIC_API_KEY", "fake-key")

from main import app  # noqa: E402 — must come after env vars are set


JWT_SECRET = "test-secret"
ALGORITHM = "HS256"


def make_session_token(
    user_id: str = "u123",
    name: str = "Test User",
    email: str = "test@example.com",
    avatar_url: str | None = None,
    linkedin_url: str = "https://linkedin.com/in/testuser",
) -> str:
    payload = {
        "user_id": user_id,
        "name": name,
        "email": email,
        "avatar_url": avatar_url,
        "linkedin_url": linkedin_url,
    }
    return jwt.encode(payload, JWT_SECRET, algorithm=ALGORITHM)


@pytest.fixture
def valid_token() -> str:
    return make_session_token()


@pytest.fixture
async def client() -> AsyncClient:
    async with AsyncClient(
        transport=ASGITransport(app=app), base_url="http://test"
    ) as ac:
        yield ac
