# Project Context
fun-outreach is an AI-powered outreach tool for B2B founders. Given a target LinkedIn URL,
it researches the person's human psychology profile (not just their career), finds common
ground with the user's own profile, and generates 3 psychologically-backed first messages
designed to get a reply — not to sell anything. Goal: turn cold connections warm, at scale.

# Stack
- Backend: Python 3.12, FastAPI 0.115, Anthropic SDK 0.40, Apify Client (anchor/linkedin-profile-scraper), python-jose
- Frontend: Next.js 16, React 19, TypeScript 5, Tailwind CSS 4
- LinkedIn data: Apify (anchor/linkedin-profile-scraper actor) — NOT Proxycurl
- AI: claude-sonnet-4-6 (psychology analysis + sender context), claude-opus-4-6 (message generation)
- Auth: LinkedIn OAuth 2.0 (openid/profile/email scopes) + httpOnly JWT cookie (7-day expiry)
- Tests: pytest + pytest-asyncio + respx (backend), vitest + @testing-library/react (frontend)

# Quality Standards
- All code must have error handling for edge cases
- No TODO comments in merged code
- Every API endpoint needs input validation
- Test coverage minimum: 80%

# Design Standards
- Use ui-ux-pro-max for all UI work
- Generate design system before writing frontend code
- No default/generic styling
- Accessibility: WCAG 2.1 AA minimum

# Self-Evolution Rules
- After every bug fix: run /compound
- After every code review: update patterns here
- When an agent makes a mistake: add prevention rule

# Workflow Rules
- Always create a feature branch before starting work
- Always write tests for new code (pytest for backend, vitest for frontend)
- After /work completes, commit to the feature branch
- Never commit directly to main

# Learned Patterns