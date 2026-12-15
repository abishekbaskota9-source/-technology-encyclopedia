# Research Progress Report — 2026-12-15

## Scope
Primary-source research and searchable database maintenance focused on AI agent evaluation, industrial cybersecurity/IIoT, OPC UA security, and hydropower governor/excitation engineering.

## Work completed

### New resources added and manually reviewed (2)
1. `ai-331` — Google Cloud Gen AI Agent Evaluation
   - Official documentation: https://docs.cloud.google.com/gemini/platform/models/evaluation/agents
   - Reviewed final-response and trajectory evaluation, exact trajectory match, supported agent patterns and custom metrics.
   - Caveat: execution requires configured Google Cloud services; availability, supported SDK versions and charges may vary.
2. `industry-744` — IEC PAS 62443-1-6:2025 — Applying IEC 62443 to IIoT
   - Official catalogue: https://webstore.iec.ch/en/publication/102885
   - Reviewed scope, edition, publication date, stability date and listed catalogue price.
   - Catalogue showed CHF 260; this is a paid Publicly Available Specification, not a claim that the document is free.
   - Caveat: PAS status and lifecycle differ from normative International Standards; recheck the IEC catalogue before procurement.

### Existing records updated and manually reviewed (4)
- `ai-330` — NVIDIA NeMo Evaluator: checked official NVIDIA documentation and Google Cloud agent-evaluation documentation to clarify model-vs-agent evaluation and trajectory metrics.
- `industry-742` — OPC UA Online Reference: checked OPC Foundation reference and IEC 62541-2:2026 catalogue record for the OPC UA security model.
- `industry-743` — Joint OT Cybersecurity Asset Inventory Guidance: checked CISA guidance and ISA/IEC 62443 series overview.
- `hydropower-151` — U.S. DOE Hydropower Supply Chain Report: checked governor, hydraulic power unit, wicket-gate actuation and excitation-system sections.

All four records now explicitly carry `status: Verified`, `verificationLevel: Manual primary-source review`, updated evidence and caveats.

## Audited database counts after commit
- Total records: **1,336**
- New records added: **2**
- Existing records updated: **4**
- Manual primary-source reviewed records in current JSON: **6**
- Department counts:
  - AI: 160
  - Industry & Corporate: 172
  - Electrical Engineering: 126
  - Hydropower: 151
  - Mechanical Engineering: 114
  - Civil Engineering: 135
  - Electronics & Embedded: 107
  - Robotics & Automation: 119
  - Software & Computer Science: 130
  - Cloud & Cybersecurity: 122
- Duplicate IDs: **0**
- Duplicate canonical URLs (host case/www prefix, query and trailing-slash normalization): **0**

## Schema completeness audit
The database is structurally mixed: all records have ID, name, department, subcategory, type, URL, description, uses, audience and lastChecked. Many older records do not contain richer evidence/governance fields:
- Missing industry: 1,090
- Missing organizationType: 1,090
- Missing access: 1,090
- Missing pricing: 1,107
- Missing docs: 1,143
- Missing evidence: 1,053
- Missing verificationNotes: 1,035

These are missing-field counts, not proof that every such record is invalid; they show where legacy records need enrichment. Do not describe the full database as having zero missing fields.

## Audit correction / limitation
The 2026-12-14 report claimed 15 manually reviewed records. A fresh parse of the actual `data/resources.json` at the start of this run found **zero** records with `verificationLevel: Manual primary-source review`; all existing records were marked either automated URL check or not verified. That earlier count could not be substantiated from the current repository state. This report uses the fetched JSON as the source of truth and does not carry forward the unsupported total.

## Sources checked (7 unique official URLs)
- https://docs.nvidia.com/nemo/evaluator/
- https://docs.cloud.google.com/gemini/platform/models/evaluation/agents
- https://reference.opcfoundation.org/
- https://webstore.iec.ch/en/publication/81514
- https://www.cisa.gov/sites/default/files/2025-08/joint-guide-foundations-for-OT-cybersecurity-asset-inventory-guidance_508c.pdf
- https://www.isa.org/standards/isa-62443-series-of-standards
- https://www.energy.gov/sites/default/files/2022-02/Hydropower%20Supply%20Chain%20Report%20-%20Final.pdf

## Next steps
1. Enrich legacy records in batches, prioritizing AI, Industry & Corporate, Electrical Engineering and Hydropower.
2. Separate URL reachability from content-level verification in the UI and database filters.
3. Add electrical protection relay and substation automation primary manuals.
4. Add hydropower OEM-specific turbine, governor, excitation and generator manuals; DOE's report is system-level context, not an OEM specification.
5. Continue ERP/MES/PLM/SCM, banking core, telecom OSS/BSS and SME/enterprise platform coverage.
6. Continue AI fundamentals, multimodal, speech, recommendation, robotics, edge AI, accelerators, MLOps, privacy, security and governance coverage.

## Commit
- Database commit: `8ca1ddac8f35f8c1e26b6d7138dafebe78f3d257`
- Database path: `data/resources.json`
