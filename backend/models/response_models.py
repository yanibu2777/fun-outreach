from pydantic import BaseModel
from typing import Literal


class PsychologyProfile(BaseModel):
    personality_type: str
    communication_style: str
    biggest_accomplishments: list[str]
    recent_interests: list[str]
    engagement_triggers: list[str]
    likely_to_ignore: list[str]
    human_side: str
    summary: str


class TargetProfile(BaseModel):
    name: str
    headline: str | None
    avatar_url: str | None
    psychology: PsychologyProfile


class SenderContext(BaseModel):
    strengths_to_lead_with: list[str]
    common_ground: list[str]
    conversation_starters: list[str]
    what_to_avoid: list[str]


class MessageReasoning(BaseModel):
    why_this_angle: str
    technique_used: str
    risk_factors: str
    confidence: Literal["high", "medium", "low"]


class Message(BaseModel):
    id: str
    angle: Literal["curiosity", "common_ground", "admiration_challenge"]
    angle_label: str
    subject_line: str | None
    body: str
    psychological_reasoning: MessageReasoning


class AnalyzeMeta(BaseModel):
    analysis_version: str
    target_data_freshness: str | None
    processing_time_ms: int


class AnalyzeResponse(BaseModel):
    target_profile: TargetProfile
    sender_context: SenderContext
    messages: list[Message]
    meta: AnalyzeMeta


class UserSession(BaseModel):
    user_id: str
    name: str
    email: str | None
    avatar_url: str | None
    linkedin_url: str
