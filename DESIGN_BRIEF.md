# Design Brief: fun-outreach
**Date:** 2026-03-03
**Strategist:** Design Brief Strategist
**Version:** 1.0

---

## Overview

fun-outreach is an AI-powered outreach tool that turns cold connections into warm ones — at scale, without losing the human feel. It does the research and writing labor so founders can send their own version of clever, relationship-first outreach 50x more often than they could manually. Unlike data-enrichment tools that treat outreach as an information problem, fun-outreach treats it as a human psychology problem — and optimizes for one thing: a reply.

---

## 1. Target User

**Primary Archetype:** JJ — Founder-led, relationship-native, outreach-capable but time-constrained

JJ is a B2B SaaS founder, typically CEO, running a product in the $~/month subscription range. His company is mostly inbound and referral-driven — he's not a sales grinder. But he's sharp about relationships: he already knows that the best outreach doesn't lead with a pitch, it leads with genuine curiosity about the other person. He's done it manually — reached out to a professor in Montreal asking for lunch when traveling there, betting the professor would check his profile before replying. It worked. The problem is he can do this for maybe 3 people a week. He needs to do it for 200. He has tried or is aware of tools like Clay and Apollo, but the output feels robotic, result-driven, and cold — defeating the entire purpose. He doesn't need to be convinced that warm outreach works. He needs someone to do the hard part so he can do it at volume.

---

## 2. Desired Emotional Response

**First Use:** "This actually sounds like me — and it's clever."
The founder feels a flash of genuine surprise. Not at the technology, but at the output. It doesn't sound AI-generated. It sounds like the best version of how they'd write it themselves.

**Ongoing Use:** Unstoppable with taste intact.
After 30 uses, the emotional job shifts from surprise to confidence. JJ feels like he has a sharp creative collaborator who has learned his voice, does the research, drafts the message, and lets him approve. He's still in the driver's seat — his judgment, his taste — but the bottleneck between knowing good outreach works and actually doing it at scale is gone. He feels unstoppable.

The distinction between first and ongoing use matters for retention. The first-use emotion is about trust in the output. The ongoing emotion is about trust in the collaborator. The product must earn both — and they require different design investments. First use demands output quality. Ongoing use demands the system learning the founder's voice over time.

---

## 3. What This Product Is NOT

- **Not a data enrichment tool.** fun-outreach is not Clay with better copy. It does not believe that personalization is primarily an information problem. Professional data is only half the equation.
- **Not a sales automation platform.** The first message is never about the product or service being sold. fun-outreach explicitly refuses the assumption that outreach should lead with intent to sell.
- **Not an accuracy-first tool.** A message that is 90% accurate and 100% fun beats a message that is 100% accurate and 0% fun. The optimization target is a reply, not a complete data profile.
- **Not a spreadsheet or pipeline manager.** fun-outreach is a creative collaborator, not a CRM. It should never feel like work.

The philosophical stance this represents: outreach failure is not a data problem, it is a human psychology problem. Every tool in this space has bet on data. fun-outreach bets on people.

The internal temptation to resist: the pull toward accuracy, completeness, and thoroughness. These look like quality but produce cold output. The team must consistently choose fun over complete.

---

## 4. The One Memorable Thing

> "It's the only tool that actually turns cold outreach into a warm connection."

This is the North Star. Not "more meetings booked" — that's a downstream result. Not "saves you hours" — that's a feature benefit. The core promise is a change in the temperature of a relationship: from cold to warm, at scale, without losing the human feel.

Every design decision should be tested against this. If a feature makes outreach faster but colder, it is wrong for this product. If a UX pattern adds configuration but increases accuracy, it is wrong for this product. The warmth of the connection is the product — everything else is in service of that.

---

## 5. Visual Mood & Aesthetic Direction

**Keywords:** Warm, mischievous, confident, alive, intentional

**References:**
- **A well-designed friend's home office** — Personal, tasteful, considered. Not corporate. A space that belongs to someone with taste and a point of view. Communicates: you are among friends here.
- **Dance culture** — Energetic, connective, two people finding a rhythm together. Nobody is performing a transaction. The energy is about vibing, opening up, moving together. Communicates: this is alive, not clinical.
- **Home Alone (film)** — Clever, mischievous, confident, a little cheeky — but warm and never mean. Kevin McCallister is always in control, always having fun, and you root for him. Wit without cruelty. Playfulness without chaos. Communicates: fun-outreach enjoys what it does.

The visual direction synthesizes these references into something rare for B2B tooling: a product with a personality. The aesthetic is warm but alive — not the cold blue of a SaaS dashboard, not the aggressive red of a sales platform. It should feel like it has a sense of humor. The fun comes from cleverness, not from loudness — this is not neon and confetti. It is wit expressed through sharp microcopy, smart micro-interactions, and a layout that feels considered and personal. When JJ looks at a drafted message before sending, it should feel like reading something over a good cup of coffee — calm workspace, but the messages themselves feel alive.

---

## 6. Anti-Patterns

**Visual Anti-Patterns:**
- **No spreadsheet or data-table UI.** Rows, columns, dense tables, clinical field layouts — anything that looks like Excel or a CRM pipeline is an immediate failure state. This is the single strongest visual anti-pattern for this product.
- **No enterprise SaaS aesthetic.** Cold greys, form-heavy layouts, sidebar navigation packed with configuration options — the visual language of "serious business software" is antithetical to the warmth and personality this product must project.

**UX Anti-Patterns:**
- **No excessive manual configuration.** The product should do the thinking. Setup screens, persona configuration fields, "tell us about your ICP" flows — every required input before the product delivers value is a tax on trust. fun-outreach should feel like it already knows what to do.
- **No guilt-based re-engagement.** "You haven't sent outreach in 3 days" framing attaches negative emotion to the product. Urgency manufactured through anxiety is explicitly off-limits. Re-engagement must be pull, not push — make coming back feel like an opportunity, not a reminder of failure.
- **No anxiety-driven mechanics.** Manufactured scarcity, dark patterns, or pressure framing that makes the founder feel like they are falling behind. Plan limits (e.g., message quotas) are acceptable when communicated clearly and functionally — not manipulatively.

**What is explicitly permitted:**
- Positive gamification: celebrate replies, wins, warm connections made, meetings booked
- Excitement-driven re-engagement: "Your last message got a reply — ready to send more?"
- Plan limits communicated as neutral, functional information

---

## Design Principles (Derived)

1. **The tool does the work, the founder makes the call.** Every interaction should reinforce that JJ is the decision-maker with taste and judgment. fun-outreach is the research assistant and ghostwriter — never the author. The founder approves, edits, and sends. Agency must always feel like it belongs to the user.

2. **Fun is not decoration — it is the product.** Warmth, wit, and personality are not a visual layer applied on top of a functional tool. They are the core mechanism by which cold connections become warm ones. Design decisions that sacrifice fun for accuracy, completeness, or efficiency are wrong decisions for this product.

3. **Earn trust through output, not onboarding.** The fastest path to a retained user is a message that gets a reply. Minimize everything between account creation and first great output. Configuration, tutorials, and setup flows are the enemy of the first-use emotional payoff.

---

## Open Questions

- **Voice learning mechanism:** How does the product learn JJ's style and preferences over time? What does the feedback loop look like — explicit ratings, implicit edits, or both? This is central to the "ongoing use" emotional promise and needs design resolution before the core flow is built.
- **Human oversight UX:** What does the review-and-approve flow look like? How much does JJ edit vs. send as-is? The design needs to make editing feel natural and fast — not like grading homework.
- **Tone guardrails:** The product is fun but "safe" — it won't produce messages that are disrespectful or offensive. How is this enforced? Is there a visible indicator of tone confidence? This affects trust on first use.
- **Research transparency:** Does JJ see what research the agent used to write the message? Showing the "why" behind a message choice could reinforce trust and the feeling that the tool actually understands the other person.
- **Sourcing (future):** The roadmap includes prospect sourcing. How does that phase change the primary user flow and the emotional arc? The brief should be revisited when sourcing enters scope.

---

## Next Steps
- [ ] Share brief with design lead
- [ ] Validate JJ archetype with 3–5 founder user interviews
- [ ] Mood board review session (references: Home Alone, dance culture aesthetics, well-designed home office spaces)
- [ ] Resolve voice learning mechanism before core flow design begins
- [ ] Brief sign-off from stakeholders
- [ ] Generate design system before any frontend code is written (per project design standards)
