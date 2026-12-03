# AI Tools & Agents Database

A focused, evidence-backed subproject of the Technology Encyclopedia.

## Objective
Identify real AI tools and operational agents that people can use in real workflows. Start from the 341 source records previously marked `Still_Useful`, deduplicate them, then validate each candidate against official product pages, documentation, pricing and access information.

## Non-negotiable rules
- A name or directory listing is not proof that a usable product or agent exists.
- Prefer official product pages, docs, API references, pricing pages, changelogs and vendor support pages.
- Never mark an item Verified unless the evidence supports the specific claims recorded.
- Record Free/Paid/Usage-based/Contact-sales separately; do not assume a free plan means free API usage.
- Record Nepal availability as Verified, Restricted, Not available, or Unknown, with evidence and date.
- Distinguish native integrations, API access, webhooks, MCP, SDKs and community connectors.
- Deduplicate by canonical product identity and official domain; retain aliases as aliases.
- Keep uncertain, inaccessible or undocumented claims as Unknown / Pending verification.

## Starting source set
- Expected input: 341 source records previously tagged `Still_Useful`.
- Import status: **not yet imported into this subproject**. Do not treat the count as 341 completed tool records.
- Candidate frameworks named in the project brief: n8n, CrewAI, OpenAI Agents SDK, Dify, LangGraph and Relevance AI. These are **research candidates**, not verified entries in this database.

## Record lifecycle
`candidate` → `official_source_found` → `documentation_reviewed` → `pricing_access_checked` → `integration_checked` → `evidence_reviewed` → `verified`

A failed, discontinued, inaccessible or non-product source should be marked accordingly and retained in the audit log rather than silently deleted.

## Data files
- `data/tools.csv`: canonical tool / agent records (header-only until evidence-backed records are added).
- `data/source_queue.csv`: research candidates and source provenance.
- `schemas/tool.schema.json`: machine-readable record contract.
- `docs/verification-rules.md`: verification and evidence policy.
- `docs/research-workflow.md`: repeatable research procedure.

## Verification date
Project scaffold created: 2026-12-03. Each record must carry its own checked date; this project date does not verify any vendor claim.
