# Technology Encyclopedia — Research and Database Audit
**Audit date:** 2026-12-23

## Work completed

### New resources added (3)
1. **AI-336 — NVIDIA Dynamo:** official NVIDIA latest documentation and architecture overview reviewed. Open-source distributed generative-AI inference framework with engine interoperability (vLLM, SGLang, TensorRT-LLM), KV-aware routing/cache management, disaggregated serving and autoscaling. Documentation currently labels Latest as v1.8.0. Hardware, runtime and deployment compatibility must be checked before adoption.
2. **INDUSTRY-751 — OPC UA Field eXchange (UAFX) Controller-to-Device release candidates:** OPC Foundation specification registry, UAFX technical specification and dated announcement reviewed. On 25 November 2026 the Foundation announced C2D release candidates for Parts 10000-85 (Base Device), 10000-86 (I/O) and 10000-88 (Motion), ready for member review. These are release candidates, not final adopted specifications.
3. **HYDROPOWER-156 — DOE Hydropower Fleet Modernization, Maintenance and Cybersecurity / Cybersecurity Value-at-Risk Framework:** official DOE program and tool descriptions reviewed. DOE describes the CVF as a free public tool for hydropower owners/operators to assess facility cybersecurity risk and investment options; DOE identifies NREL as lead and Argonne as project partner. This is a program/tool resource, not a turbine controller or mandatory standard.

### Existing records updated
- None. Existing resources were not changed in this run.

## Official source pages reviewed
1. https://docs.nvidia.com/dynamo/latest/
2. https://docs.nvidia.com/dynamo/latest/knowledge-base/overview
3. https://profiles.opcfoundation.org/document/25
4. https://reference.opcfoundation.org/specs/OPC-10000-80/full
5. https://opcfoundation.org/news/press-releases/opc-ua-fx-extends-unified-industrial-communication-from-controllers-to-field-devices/
6. https://www.energy.gov/cmei/water/fleet-modernization-maintenance-and-cybersecurity
7. https://www.energy.gov/cmei/water/articles/new-tool-helps-hydropower-plants-assess-cybersecurity-risk
8. https://www.energy.gov/cmei/water/articles/why-and-how-should-we-modernize-us-hydropower-facilities
9. https://www.nist.gov/itl/ai-risk-management-framework

**Source count:** 9 distinct official page URLs reviewed for the three new records and current AI governance context. This is source-level desk verification, not independent laboratory testing, certification or exhaustive review of every linked specification.

## Database totals after update
- Total records: **1,358**
- New records: **3**
- Existing records updated: **0**
- Explicit manual primary-source review records: **8** (5 carried forward from the prior audited state + 3 added today)
- Duplicate IDs: **0**
- Duplicate primary URLs: **0**
- Records missing checked core identity fields: **0**

### Department counts
| Department | Records |
|---|---:|
| Artificial Intelligence | 165 |
| Industry & Corporate Technology | 179 |
| Electrical Engineering | 131 |
| Hydropower | 156 |
| Mechanical Engineering | 114 |
| Civil Engineering | 135 |
| Electronics & Embedded Systems | 107 |
| Robotics & Automation | 119 |
| Software & Computer Science | 130 |
| Cloud, Networking & Cybersecurity | 122 |
| **Total** | **1,358** |

## Verification limitations
- The 8 manual-review records have explicit `verificationLevel` markers in the database. This marker means the named official source pages were reviewed for the recorded description; it does not mean the product or standard was independently tested.
- Automated URL reachability is not content verification. A full audit of all 1,358 records' evidence, pricing, canonical redirects, version status and technical claims has not been completed.
- UAFX C2D material is explicitly classified as release candidates/member review, not final specifications.
- DOE CVF is described as free/public by DOE; this does not establish that implementation, engineering or consulting services are free.
- NVIDIA Dynamo is open source, but accelerator infrastructure and managed deployment costs are separate.

## Unresolved items and next steps
1. Continue primary-source review in bounded batches, prioritizing AI platform/model/API and MLOps records, then enterprise/industrial vendors.
2. Review Electrical Engineering and Hydropower records against current IEC, IEEE, NIST, DOE and manufacturer documentation.
3. Validate canonical URLs, evidence URLs, licensing, pricing and publication/version status before promoting records.
4. Add reproducible schema, duplicate, URL and evidence-age audits; preserve an item-level change log.
5. Check GitHub Pages workflow and live deployment separately. This run verified repository contents, not the deployed website.

## Publication
- Database commit: 78f57e48fec74494ebe13f30e8785847d714bc79
