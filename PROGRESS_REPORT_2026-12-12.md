# Research and Database Audit — 2026-12-12

## Scope
Research batch focused on AI inference infrastructure, enterprise/manufacturing integration standards, and Nepal hydropower engineering guidance. Only official vendor, standards-body, and government sources were used for the records changed in this batch.

## Work completed

### Added: 1 resource
- `ai-328` — NVIDIA TensorRT-LLM.
  - Official documentation reviewed: https://docs.nvidia.com/tensorrt-llm/index.html
  - General TensorRT product documentation: https://docs.nvidia.com/tensorrt/
  - Indexed as an LLM inference optimization and serving toolkit.
  - Notes distinguish public documentation from GPU/cloud costs and caution that performance depends on hardware, model, software version and workload.

### Updated: 2 existing records
- `industry-740` — ISA-95 Series — Enterprise-Control System Integration.
  - Refreshed official series page, Part 1 product page and ISA publication announcement.
  - Recorded that ANSI/ISA-95.00.01-2025 (IEC 62264-1 Modified) replaced the 2010 Part 1.
  - Captured the displayed USD 470 list price for Part 1 as observed on 2026-12-12; pricing and access terms can change. The IEC-adopted standard has access restrictions.
  - Sources:
    - https://www.isa.org/standards/isa-95-series-of-standards
    - https://www.isa.org/standard/isa-95-00-01
    - https://www.isa.org/article/ansi-isa-95-00-01-2025-iec-62264-1-mod-published-isa-standards-news-csv-019
- `verified-20261201-017` — DoED Design Guidelines for Headworks of Hydropower Projects.
  - Rechecked the dedicated publication page and official DoED manuals catalogue.
  - Retained the existing canonical record; no duplicate was added.
  - Publication identity and official provenance are confirmed, but detailed technical clauses still require review of the full downloadable guideline.
  - Sources:
    - https://doed.gov.np/content/31/design-guidelines-for-headworks-of-hydropower-projects/
    - https://doed.gov.np/category/manuals/

## Auditable database totals after the commit

- Total records: **1,329**
- New records added: **1**
- Existing records updated: **2**
- New record promoted to a content-verified state: **1**
- Existing records re-reviewed at primary sources: **2**
- Manual primary-source review records in the dataset: **10**
- Duplicate IDs: **0**
- Duplicate normalized primary URLs (lowercase and trailing-slash normalized): **0**
- Missing required core fields: **0**

### Records by department

| Department | Records |
|---|---:|
| AI | 157 |
| Industry & Corporate | 169 |
| Electrical Engineering | 126 |
| Hydropower | 150 |
| Mechanical Engineering | 114 |
| Civil Engineering | 135 |
| Electronics & Embedded Systems | 107 |
| Robotics & Automation | 119 |
| Software & Computer Science | 130 |
| Cloud, Networking & Cybersecurity | 122 |
| **Total** | **1,329** |

### URL check status (not content-verification status)
- URL reachable: **1,167**
- Access restricted — manual review: **95**
- Needs attention — manual review: **67**

### Verification-level distribution
- Manual primary-source review: **10**
- Automated URL check — content not manually reviewed: **1,157**
- Not verified: **162**

URL reachability must not be described as content verification. The 1,167 reachable URLs are not 1,167 verified resources.

## Sources reviewed in this batch
Seven official source pages were reviewed:
1. NVIDIA TensorRT-LLM documentation.
2. NVIDIA TensorRT documentation.
3. ISA-95 series overview.
4. ISA-95.00.01-2025 product page.
5. ISA publication announcement for the 2025 Part 1 revision.
6. DoED official hydropower manuals catalogue.
7. DoED Headworks Design Guidelines publication page.

## Unresolved items and caveats
- The full DoED headworks guideline document has not yet been extracted and reviewed clause-by-clause. The record confirms the official publication page, not a complete technical validation of design provisions.
- TensorRT-LLM performance claims are vendor documentation, not independent comparative benchmarks.
- ISA standard prices and access rules can change; recheck before procurement.
- The wider directory remains unevenly content-verified. Automated URL checks do not validate claims, technical relevance, current product features, or pricing.
- Full AI and enterprise taxonomy coverage remains a continuing research task; record counts alone do not prove topic completeness.

## Next steps
1. Retrieve and review the full DoED headworks guideline PDF; index its scope and technical sections only after inspecting the document.
2. Expand hydropower OEM primary documentation for turbines, governors, excitation, generators and protection.
3. Research IEC 61850 engineering, relay configuration and substation automation from standards bodies and OEM documentation.
4. Expand enterprise architecture and banking/telecom systems using official product and technical documentation.
5. Continue AI infrastructure coverage: serving, quantization, evaluation, observability, safety and accelerator toolchains.
6. Replace URL-only status reporting with explicit content-review states and evidence-backed verification fields.
