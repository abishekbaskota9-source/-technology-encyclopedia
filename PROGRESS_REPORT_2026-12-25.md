# Technology Encyclopedia — Verified Research Batch — 2026-12-25

## Scope and quality gate
The public directory was inspected from the current `main` branch. Before this batch, `data/resources.json` contained 8 records, all carrying an approved manual-review status, the `Manual primary-source review` verification level, documentation and evidence URLs. This is the public dataset count, not the historical full-export count.

The 10,000-record objective remains a target, not an achieved result. Only unique records whose claims were checked against official primary sources were added.

## New verified records
Added 6 records:
- `ai-337` OpenAI Agents SDK
- `ai-338` LangGraph
- `ai-339` CrewAI
- `industry-752` Siemens SIMATIC S7-1500
- `electrical-844` OpenDSS — Open Distribution System Simulator
- `hydropower-157` U.S. Department of Energy — Hydropower Basics

Primary-source pages reviewed during this batch:
1. OpenAI Agents SDK official documentation
2. OpenAI Agents SDK official GitHub repository
3. OpenAI Agents SDK official guardrails documentation
4. LangGraph official overview documentation
5. LangGraph official persistence documentation
6. CrewAI official introduction documentation
7. Siemens official SIMATIC S7-1500 product page
8. EPRI OpenDSS official capabilities documentation
9. EPRI OpenDSS official workflow documentation
10. EPRI OpenDSS official installation documentation
11. U.S. Department of Energy Hydropower Basics
12. U.S. Department of Energy How Hydropower Works

## Engineering safeguard
The prior scheduled URL-check script changed editorial `status` and `verificationLevel` values based only on HTTP reachability. That conflated link availability with manual content verification and could hide valid records from the public directory. The script now updates only the separate `urlCheck` field and never changes editorial verification fields or the manual review date.

A new verified-only quality gate checks required fields, approved statuses, the manual-review level, evidence URLs, unique IDs and canonical primary URLs. This is a structural/provenance gate, not an automated substitute for reading primary sources.

## Measured counts
- Public records before batch: 8
- Newly manually verified records added: 6
- Public records after batch: 14
- Departments represented after batch: AI 6; Industry & Corporate 4; Electrical 2; Hydropower 2
- New primary-source pages manually reviewed: 12
- New records with a non-empty evidence list: 6
- Candidate records promoted without manual review: 0
- 10,000 target achieved: No

## Remaining work and limitations
- Continue expansion across all taxonomy areas, especially electrical protection, power systems, hydropower turbines/governors, industrial OT/SCADA, enterprise systems, software, hardware and cybersecurity.
- The public site does not yet contain 10,000 verified records.
- The scheduled Technology Encyclopedia automation is enabled daily; this run's automation instruction was updated to require actual repository work, verified-only publication, measured reporting and deployment checks. Background execution and each future commit/deployment must be checked from run history; they are not guaranteed merely by enabling the schedule.
- The separate AI tools/agents research subproject remains a scaffold; it is not evidence that autonomous vendor-research agents are deployed inside the website.
