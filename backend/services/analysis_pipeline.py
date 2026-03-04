import asyncio
import time
from services.proxycurl_service import fetch_linkedin_profile
from services.claude_service import (
    analyze_target_psychology,
    analyze_sender_context,
    generate_messages,
)


async def run_analysis(target_url: str, sender_url: str) -> dict:
    """
    Full analysis pipeline:
    1. Fetch both profiles in parallel (Proxycurl)
    2. Analyze target psychology (Claude sonnet)
    3. Analyze sender context against target (Claude sonnet)
    4. Generate 3 messages (Claude opus)
    """
    start = time.time()

    # Parallel Proxycurl fetches — saves ~2-4 seconds
    target_raw, sender_raw = await asyncio.gather(
        fetch_linkedin_profile(target_url),
        fetch_linkedin_profile(sender_url),
    )

    # Sequential Claude calls — each depends on the prior
    target_psychology = await analyze_target_psychology(target_raw)
    sender_context = await analyze_sender_context(sender_raw, target_psychology)
    messages = await generate_messages(target_psychology, sender_context)

    processing_ms = int((time.time() - start) * 1000)

    return {
        "target_profile": {
            "name": target_raw["name"],
            "headline": target_raw["headline"],
            "avatar_url": target_raw["avatar_url"],
            "psychology": target_psychology,
        },
        "sender_context": sender_context,
        "messages": messages,
        "meta": {
            "analysis_version": "1.0",
            "target_data_freshness": target_raw.get("last_updated"),
            "processing_time_ms": processing_ms,
        },
    }
