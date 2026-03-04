from fastapi import APIRouter, Depends, HTTPException
from middleware.auth import require_auth
from models.request_models import AnalyzeRequest
from models.response_models import AnalyzeResponse, UserSession
from services.analysis_pipeline import run_analysis
from services.proxycurl_service import ProfileNotFoundError, ProxycurlRateLimitError
from services.claude_service import AnalysisFailedError

router = APIRouter()


@router.post("/analyze", response_model=AnalyzeResponse)
async def analyze(
    request: AnalyzeRequest,
    user: UserSession = Depends(require_auth),
):
    """
    Analyze a LinkedIn profile and generate 3 personalized outreach messages.
    The sender's LinkedIn URL is taken from the authenticated user's session.
    """
    try:
        result = await run_analysis(
            target_url=request.target_linkedin_url,
            sender_url=user.linkedin_url,
        )
        return result
    except ProfileNotFoundError as e:
        raise HTTPException(status_code=404, detail=e.to_dict())
    except ProxycurlRateLimitError as e:
        raise HTTPException(status_code=429, detail=e.to_dict())
    except AnalysisFailedError as e:
        raise HTTPException(status_code=500, detail=e.to_dict())
