# 10,000+ Resource Expansion Plan

Status: approved target; research execution is incremental.
Baseline snapshot: 2026-12-01
Repository: abishekbaskota9-source/-technology-encyclopedia

## Target and quality rule

Target: at least 10,000 unique, useful technology resources. A resource may be an organization, vendor, product/platform, official documentation collection, research lab, standards body/specification, open-source project, dataset, developer tool, or documented corporate technology case study.

A record is not counted as verified merely because it appears in a third-party directory, search result, GitHub topic page, or vendor list. Each Verified record must have a working canonical official URL and primary evidence supporting what the entry claims. Where primary evidence cannot be checked, retain it as Candidate/Pending and state the blocker. Do not inflate totals with URL variants, duplicate products, generic category pages, or unrelated learning content.

## Planning allocation (targets, not completed counts)

| Major division | Target |
|---|---:|
| Artificial Intelligence | 1,500 |
| Industry & Corporate Technology | 2,000 |
| Electrical Engineering & Power Systems | 800 |
| Hydropower | 400 |
| Computer Science, IT & Software Engineering | 1,200 |
| Hardware, Electronics & Embedded Systems | 800 |
| Mechanical Engineering | 500 |
| Civil Engineering & Infrastructure Technology | 500 |
| Robotics, Automation & Control | 600 |
| Cloud, Networking & Cybersecurity | 900 |
| Telecom, Energy, Transport, Logistics, Healthcare & AgriTech | 800 |
| Research institutions, standards, cross-domain datasets & technical platforms | 0* |
| **Total** | **10,000** |

*Cross-domain resources should be assigned to their primary division and cross-tagged; do not double-count them to reach the target. The final allocation may be adjusted as evidence-backed discovery reveals the real ecosystem.

## Discovery source strategy

Use discovery catalogs only to identify candidates. Verify each candidate against its own official website, official documentation, official repository, standards publisher, regulator, research institution, or corporate primary publication.

High-yield discovery sources to mine and then verify:
- AI: Hugging Face model/dataset/space catalogs; official model and API documentation; MLCommons; Papers with Code only as a discovery index; official framework and accelerator documentation.
- Open source and infrastructure: GitHub organization/repository APIs; CNCF landscape; Linux Foundation project landscapes; Apache Software Foundation project directory; Eclipse Foundation projects; OpenSSF projects.
- Enterprise and industry: official vendor product catalogs and docs from ERP/CRM/SCM/MES/PLM/ITSM/BI/cloud/industrial automation vendors; ISA, OPC Foundation, ODVA, PI, MESA and relevant industry consortia.
- Standards: ISO, IEC, IEEE SA, IETF RFC, W3C, 3GPP, ITU, NIST, ETSI, ASME, ASCE, NFPA and national standards/regulator catalogs. Record paywall/access caveats; never reproduce restricted standards text.
- Research: official university laboratory directories, national laboratories, research institutes, corporate research labs and official project pages.
- Hydropower/electrical: DoED, NEA, ADB, World Bank, IFC, IEA, IEC, IEEE, CIGRE, USACE, USBR and original turbine/generator/governor/protection/SCADA OEM documentation.
- Industry verticals: official manufacturers, operators, engineering firms, software vendors, research centers and regulator technical portals across manufacturing, mining, construction, healthcare, agriculture, finance, utilities and logistics.

Third-party catalogs may be used to prioritize candidates but are not evidence of a vendor's capabilities, pricing, licensing or current product status.

## Required record fields

Required: stable id, name, department, subcategory, resource type, canonical official URL, concise factual description, concrete use cases, intended audience, status, lastChecked, tags, industry, organizationType, evidence URLs, and verificationNotes.

When available, also record: official docs URL, official repository URL, access model, pricing model and official pricing URL, supported standards/protocols, geography/jurisdiction, product lifecycle/status, license, and related-resource IDs.

Use explicit values such as "Not stated in reviewed source", "Requires account", "Paid standard", "Contact sales", or "Not verified" rather than guessing.

## Verification and deduplication

1. Normalize URLs: lowercase host, remove tracking parameters and fragments, normalize trailing slash, retain meaningful path and locale only when it changes the resource.
2. Deduplicate by canonical URL first, then by official product/project identity. A company and its distinct products may each have records only when each has independent value and evidence.
3. Verify claims from primary pages. Prefer product documentation over marketing copy for technical features.
4. Capture the verification date and exact evidence URLs.
5. Distinguish verified, candidate/pending, inaccessible, discontinued, and needs-review states.
6. Recheck redirects, changed product names, sunset services, licensing, pricing and version-specific documentation.
7. Never turn an inaccessible page into a Verified record solely because a search snippet exists.

## Execution batches

- Batch A: establish schema audit, canonical URL deduplication and taxonomy coverage.
- Batch B: ingest high-yield official catalogs in machine-readable form where permitted; retain source provenance and candidate status.
- Batch C: verify candidate records in domain-specific batches; enrich features, users, docs, pricing and caveats.
- Batch D: run duplicate, broken-link, missing-field and unsupported-claim checks; publish verified-only and full exports.
- Batch E: publish a dated progress report with actual counts by department and status, source coverage, unresolved items and next batch.

## Progress reporting contract

Every run must report actual measured values only:
- current total records and unique canonical URLs
- newly discovered candidates
- newly verified records
- updated records
- duplicate records/URLs removed or flagged
- primary sources checked
- broken/inaccessible sources
- records missing required fields
- counts by division and verification status
- blockers and next actionable batch

Do not report the 10,000 target as achieved until the repository contains at least 10,000 unique qualifying records. Do not describe candidate records as verified.
