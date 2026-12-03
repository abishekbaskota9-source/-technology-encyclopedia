# Practical AI Tools & Agents — Initial Verified Catalogue

**Review date:** 2026-12-03  
**Repository branch:** `feature/practical-ai-tools-agents`  
**Scope:** Real-life AI agents, orchestration frameworks and business automation tools.

## What this batch contains

Nine tools with official product/documentation evidence:

| Tool | Best fit | Deployment / access note |
|---|---|---|
| n8n | Business workflow automation and AI agents | Cloud or self-hosted; agent feature noted as Preview in reviewed docs |
| OpenAI Agents SDK | Code-first agents and tool use | Python/TypeScript; API/model charges separate |
| CrewAI | Teams of specialist agents | Open-source framework; hosted/enterprise terms separate |
| Dify | Low-code LLM apps, RAG and agent workflows | Cloud or self-hosted |
| Flowise | Visual agent and LLM workflow prototyping | Open-source self-hosting |
| LangGraph | Stateful, long-running agent orchestration | Open-source framework; hosted services separate |
| Relevance AI | No-code agents and multi-agent workforces | Cloud platform; check account quotas |
| Botpress | Customer-support and conversational agents | Cloud; Free tier snapshot below |
| Make AI Agents | AI decision steps inside business automations | Official documentation says paid Make plans |

## Practical deployment examples

### 1. Small-business lead handling
**Suggested stack:** Website form → n8n → AI classification → CRM → human approval → WhatsApp/email.

Use the agent to classify and draft. Keep human approval before sending external messages or changing customer records.

### 2. Internal knowledge assistant
**Suggested stack:** Dify or Flowise + approved company documents + model provider + website/chat interface.

Test retrieval against a set of known questions. Do not upload confidential customer data until data handling and access controls are reviewed.

### 3. Research and reporting team
**Suggested stack:** CrewAI or OpenAI Agents SDK; use specialist research, verification and writing agents.

Require source URLs for factual claims and a human reviewer before publishing.

### 4. Long-running workflow with approval
**Suggested stack:** LangGraph for stateful orchestration, or n8n for a visual workflow with an approval step.

Test interruptions, retries and duplicate events before production use.

## Pricing and Nepal availability

- Pricing details are recorded only where a current official source was reviewed.
- n8n Starter was shown at €20/month billed annually on its official pricing page on the review date; the self-hosted Community Edition is also documented.
- Botpress Free was shown at $0 with 100 conversations/month, 3 seats and 3 AI agents on the reviewed pricing page.
- Make AI Agents were documented as available on paid Make plans.
- Other entries have no numeric price recorded because the reviewed official sources did not establish a reliable current figure.
- **Nepal availability is not independently confirmed for any entry in this batch.** Signup, payment-card acceptance, local taxes, API region restrictions and third-party model access must be checked separately.

## Verification standard

**Verified** in this catalogue means the official source reviewed supports the stated product capability. It does not mean:
- independent performance or security testing;
- guaranteed uptime or business outcomes;
- Nepal-specific billing eligibility;
- current pricing beyond the captured official pricing snapshot;
- suitability for production without configuration and testing.

## Product naming watchlist

Zapier's official help documentation says the standalone Zapier Agents product is migrating to **AI by Zapier** inside the Zap editor. It is therefore listed as a watchlist item rather than counted as a separate current product in this batch.

## Files

- Structured catalogue: [`data/practical-ai-tools-agents.json`](./data/practical-ai-tools-agents.json)
- Main encyclopedia data remains unchanged in this initial focused batch.

## Next research batch

1. Audit existing 150 AI records for practical tools already present, duplicates and stale links.
2. Research AI video/image/audio tools separately.
3. Research research/data and coding agents separately.
4. Capture official pricing, Nepal account/payment checks and setup tutorials where verifiable.
5. Add entries to the main directory only after checking canonical URL and ID uniqueness.
