import json
import anthropic
from prompts.target_psychology import SYSTEM_PROMPT as TARGET_SYS, USER_PROMPT as TARGET_USER
from prompts.sender_profile import SYSTEM_PROMPT as SENDER_SYS, USER_PROMPT as SENDER_USER
from prompts.message_generation import SYSTEM_PROMPT as MSG_SYS, USER_PROMPT as MSG_USER

client = anthropic.AsyncAnthropic()


class AnalysisFailedError(Exception):
    def __init__(self, stage: str, detail: str = ""):
        self.stage = stage
        self.detail = detail
        super().__init__(f"Analysis failed at stage '{stage}': {detail}")

    def to_dict(self) -> dict:
        return {
            "error": "analysis_failed",
            "message": "Profile data was fetched but analysis could not be completed.",
            "stage": self.stage,
        }


async def analyze_target_psychology(profile: dict) -> dict:
    current_role = profile.get("current_role", {})
    response = await client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1500,
        system=TARGET_SYS,
        messages=[
            {
                "role": "user",
                "content": TARGET_USER.format(
                    name=profile.get("name", ""),
                    headline=profile.get("headline") or "not listed",
                    summary=profile.get("summary") or "not listed",
                    current_role_title=current_role.get("title", ""),
                    current_role_company=current_role.get("company", ""),
                    location=profile.get("location") or "not listed",
                    experience_json=json.dumps(profile.get("experiences", []), indent=2),
                    education_json=json.dumps(profile.get("education", []), indent=2),
                    skills=", ".join(profile.get("skills", [])) or "not listed",
                    recent_posts=json.dumps(profile.get("recent_posts", []), indent=2),
                    recommendations=json.dumps(profile.get("recommendations", []), indent=2),
                    volunteer=", ".join(filter(None, profile.get("volunteer", []))) or "none listed",
                ),
            }
        ],
    )
    return _parse_json_response(response.content[0].text, "target_psychology")


async def analyze_sender_context(sender_profile: dict, target_psychology: dict) -> dict:
    response = await client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1000,
        system=SENDER_SYS,
        messages=[
            {
                "role": "user",
                "content": SENDER_USER.format(
                    sender_profile_json=json.dumps(sender_profile, indent=2),
                    target_psychology_json=json.dumps(target_psychology, indent=2),
                ),
            }
        ],
    )
    return _parse_json_response(response.content[0].text, "sender_context")


async def generate_messages(target_psychology: dict, sender_context: dict) -> list:
    response = await client.messages.create(
        model="claude-opus-4-6",
        max_tokens=2500,
        system=MSG_SYS,
        messages=[
            {
                "role": "user",
                "content": MSG_USER.format(
                    target_psychology_json=json.dumps(target_psychology, indent=2),
                    sender_context_json=json.dumps(sender_context, indent=2),
                ),
            }
        ],
    )
    return _parse_json_response(response.content[0].text, "message_generation")


def _parse_json_response(text: str, stage: str) -> dict | list:
    """Parse Claude's JSON response, defensively stripping markdown fences."""
    text = text.strip()
    if text.startswith("```"):
        lines = text.split("\n")
        # Remove opening fence line and closing fence line
        lines = lines[1:]
        if lines and lines[-1].strip() == "```":
            lines = lines[:-1]
        text = "\n".join(lines).strip()

    try:
        return json.loads(text)
    except json.JSONDecodeError as e:
        raise AnalysisFailedError(stage=stage, detail=str(e))
