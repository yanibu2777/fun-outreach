import os
import httpx
from datetime import datetime, timedelta, timezone
from fastapi import APIRouter, Depends, HTTPException, Response
from fastapi.responses import RedirectResponse
from jose import jwt
from middleware.auth import require_auth, JWT_SECRET, ALGORITHM
from models.response_models import UserSession

router = APIRouter()

LINKEDIN_CLIENT_ID = os.getenv("LINKEDIN_CLIENT_ID", "")
LINKEDIN_CLIENT_SECRET = os.getenv("LINKEDIN_CLIENT_SECRET", "")
LINKEDIN_REDIRECT_URI = os.getenv(
    "LINKEDIN_REDIRECT_URI", "http://localhost:8000/auth/linkedin/callback"
)
FRONTEND_URL = os.getenv("FRONTEND_URL", "http://localhost:3000")
JWT_EXPIRY_DAYS = int(os.getenv("JWT_EXPIRY_DAYS", "7"))

LINKEDIN_AUTH_URL = "https://www.linkedin.com/oauth/v2/authorization"
LINKEDIN_TOKEN_URL = "https://www.linkedin.com/oauth/v2/accessToken"
LINKEDIN_USERINFO_URL = "https://api.linkedin.com/v2/userinfo"


@router.get("/linkedin")
def linkedin_login():
    """Redirect to LinkedIn OAuth authorization page."""
    params = (
        f"response_type=code"
        f"&client_id={LINKEDIN_CLIENT_ID}"
        f"&redirect_uri={LINKEDIN_REDIRECT_URI}"
        f"&scope=openid%20profile%20email"
        f"&state=fun-outreach"
    )
    return RedirectResponse(url=f"{LINKEDIN_AUTH_URL}?{params}")


@router.get("/linkedin/callback")
async def linkedin_callback(code: str, response: Response):
    """Handle LinkedIn OAuth callback, issue session cookie."""
    # Exchange code for access token
    async with httpx.AsyncClient(timeout=15.0) as client:
        token_response = await client.post(
            LINKEDIN_TOKEN_URL,
            data={
                "grant_type": "authorization_code",
                "code": code,
                "redirect_uri": LINKEDIN_REDIRECT_URI,
                "client_id": LINKEDIN_CLIENT_ID,
                "client_secret": LINKEDIN_CLIENT_SECRET,
            },
            headers={"Content-Type": "application/x-www-form-urlencoded"},
        )

    if token_response.status_code != 200:
        raise HTTPException(status_code=400, detail="Failed to exchange LinkedIn code")

    token_data = token_response.json()
    access_token = token_data.get("access_token")

    # Fetch user info from LinkedIn
    async with httpx.AsyncClient(timeout=15.0) as client:
        userinfo_response = await client.get(
            LINKEDIN_USERINFO_URL,
            headers={"Authorization": f"Bearer {access_token}"},
        )

    if userinfo_response.status_code != 200:
        raise HTTPException(status_code=400, detail="Failed to fetch LinkedIn profile")

    userinfo = userinfo_response.json()

    # Build LinkedIn profile URL from sub (LinkedIn member ID)
    # LinkedIn's /userinfo returns 'sub' as the member ID
    # We construct the vanity URL if available, else use member-based URL
    linkedin_sub = userinfo.get("sub", "")
    linkedin_url = (
        f"https://www.linkedin.com/in/{userinfo.get('vanityName', linkedin_sub)}"
        if userinfo.get("vanityName")
        else f"https://www.linkedin.com/in/{linkedin_sub}"
    )

    session_data = {
        "user_id": linkedin_sub,
        "name": userinfo.get("name", ""),
        "email": userinfo.get("email"),
        "avatar_url": userinfo.get("picture"),
        "linkedin_url": linkedin_url,
        "exp": datetime.now(timezone.utc) + timedelta(days=JWT_EXPIRY_DAYS),
    }

    token = jwt.encode(session_data, JWT_SECRET, algorithm=ALGORITHM)

    redirect = RedirectResponse(url=f"{FRONTEND_URL}/dashboard")
    redirect.set_cookie(
        key="session_token",
        value=token,
        httponly=True,
        secure=False,  # set True in production (requires HTTPS)
        samesite="lax",
        max_age=JWT_EXPIRY_DAYS * 86400,
    )
    return redirect


@router.get("/me")
def get_me(user: UserSession = Depends(require_auth)):
    """Return current authenticated user's session data."""
    return user


@router.post("/logout")
def logout(response: Response):
    """Clear session cookie."""
    response.delete_cookie("session_token")
    return {"message": "Logged out"}
