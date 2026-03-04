import re
from pydantic import BaseModel, field_validator

LINKEDIN_PROFILE_PATTERN = re.compile(
    r"^https://(www\.)?linkedin\.com/in/[a-zA-Z0-9\-_%]+/?$"
)


def validate_linkedin_url(v: str) -> str:
    v = v.strip().rstrip("/")
    if not LINKEDIN_PROFILE_PATTERN.match(v):
        raise ValueError(
            "Must be a valid LinkedIn profile URL "
            "(e.g., https://linkedin.com/in/username)"
        )
    return v


class AnalyzeRequest(BaseModel):
    target_linkedin_url: str

    @field_validator("target_linkedin_url")
    @classmethod
    def check_target_url(cls, v: str) -> str:
        return validate_linkedin_url(v)
