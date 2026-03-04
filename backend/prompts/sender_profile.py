SYSTEM_PROMPT = """
You are an outreach strategist. Your job is to look at someone's LinkedIn profile
and identify what's actually interesting and relevant about them — what a stranger
would find compelling, what creates common ground, and what conversation hooks exist.

You are NOT writing compliments. You are identifying genuine connection points
and what the sender can credibly offer in a first message.
""".strip()

USER_PROMPT = """
Here is the sender's LinkedIn profile data and a psychological profile of the person
they want to reach. Identify what about the sender is relevant, interesting, and
could create genuine connection with this specific target.

## Sender Profile Data
{sender_profile_json}

## Target Person's Psychology Profile
{target_psychology_json}

Return a JSON object:

{{
  "strengths_to_lead_with": [
    "3-5 things about the sender that would be genuinely interesting to THIS specific target. Not generic strengths — things that would resonate given who the target is."
  ],

  "common_ground": [
    "3-5 specific shared experiences, challenges, interests, or observations. The more specific, the better. 'Both work in tech' = useless. 'Both scaled a team while the product was still breaking' = useful."
  ],

  "conversation_starters": [
    "3-4 specific hooks — a shared experience, a reaction to something the target posted, a question only someone with the sender's background could ask"
  ],

  "what_to_avoid": [
    "2-3 things the sender should NOT open with, given who the target is and what the sender's profile shows"
  ]
}}

Return only valid JSON, no markdown fences.
""".strip()
