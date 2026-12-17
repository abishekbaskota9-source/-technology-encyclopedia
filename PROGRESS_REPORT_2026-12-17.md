# Technology Encyclopedia — Progress Report — 2026-12-17

## Work completed

- Re-fetched and parsed `data/resources.json` from the repository default branch before editing.
- Manually reviewed NVIDIA NeMo Guardrails against five unique primary-source pages: NVIDIA's current documentation landing page, library guide, library overview, agentic-security reference, and NVIDIA's official GitHub repository.
- Updated existing record `ai-326`; did not add a duplicate because the canonical documentation URL and resource were already present.
- Corrected the record's technical description, uses, intended audience, industry, organization type, access/pricing caveats, evidence URLs, tags, verification date, and trust notes.
- Committed the updated database and recalculated counts from the exact committed dataset.

## Audited counts

| Measure | Count |
|---|---:|
| Total records | 1,338 |
| New records added | 0 |
| Existing records updated | 1 |
| Manually primary-source verified records | 10 |
| URL reachable; content not manually reviewed | 1,154 |
| Access restricted; not verified | 98 |
| Needs attention; not verified | 76 |
| Duplicate IDs found in this audit | 0 (existing prior audit value; no full duplicate scan rerun) |
| Duplicate canonical URLs found in this audit | 0 (existing prior audit value; no full duplicate scan rerun) |
| Missing core fields | Not re-audited in this run |

Department totals, recalculated from the fetched JSON:

| Division | Records |
|---|---:|
| Artificial Intelligence | 160 |
| Industry & Corporate Technology | 173 |
| Electrical Engineering | 127 |
| Hydropower | 151 |
| Mechanical Engineering | 114 |
| Civil Engineering | 135 |
| Electronics & Embedded | 107 |
| Robotics & Automation | 119 |
| Software & Computer Science | 130 |
| Cloud & Cybersecurity | 122 |
| **Total** | **1,338** |

## Evidence checked

1. https://docs.nvidia.com/nemo/guardrails/latest/index.html
2. https://docs.nvidia.com/nemo/guardrails/latest/about-nemo-guardrails-library/overview
3. https://docs.nvidia.com/nemo/guardrails/latest/configure-guardrails/guardrail-catalog/agentic-security
4. https://docs.nvidia.com/nemo/guardrails/get-started/use-with-ai-agent
5. https://github.com/NVIDIA-NeMo/Guardrails

## Technical findings and caveats

NeMo Guardrails supplies configurable checks for input/output, retrieved content, tool calls and tool results; its agentic-security guidance includes injection detection and validation of tool names/arguments. It can detect or mask PII and support evidence-grounding checks for RAG. These are configurable controls, not a guarantee of safety. Applications must isolate credentials from model context, validate/sanitize tool inputs, inspect tool results, monitor agent actions, and test policies against their own threat model. Match documentation to the installed version; the upstream repository notes deprecation of legacy `LLMRails` in favor of the newer `Guardrails` API.

Pricing: the library is Apache-2.0 open source; infrastructure, hosted inference and third-party APIs may incur separate costs. No universal hosted-service price was asserted.

## Unresolved items

- No fresh manual verification was performed for the other 1,328? No: 1,328? The dataset contains 1,338 total, of which 10 are manually verified; therefore 1,328 remain outside the manually verified category.
- The 1,154 URL-reachable records still have content marked as not manually reviewed.
- 98 access-restricted and 76 needs-attention records remain unverified.
- This run did not execute a fresh full duplicate-URL/ID scan or full required-field audit.
- No website deployment status was checked in this run.

## Next steps

1. Continue manual source verification in high-risk technical domains: AI agent security and model evaluation; OT/ICS cybersecurity; electrical protection and IEC 61850; hydropower turbine, governor, excitation and generator systems.
2. Run a deterministic full audit for duplicate IDs, normalized canonical URLs, required fields, evidence URLs, classification consistency and verification-state consistency.
3. Keep URL reachability separate from content verification.
4. Enrich legacy records with intended users, access/pricing caveats, organization type, evidence and trust notes before changing their verification status.
