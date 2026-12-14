# Research Progress Report — 2026-12-14

## Scope
Substantive research and searchable database expansion across AI model evaluation, industrial interoperability, OT cybersecurity and hydropower electromechanical systems.

## Work completed

### New resources added and manually verified
1. `ai-330` — NVIDIA NeMo Evaluator
   - Official docs: https://docs.nvidia.com/nemo/evaluator/
   - Reviewed home, installation, architecture and quickstart pages, plus the official NVIDIA-NeMo/Evaluator repository.
   - Covers benchmark environments, pluggable solvers, model/agent evaluation, reports, run comparisons and quality gates.
2. `industry-742` — OPC UA Online Reference — OPC Foundation
   - Official reference: https://reference.opcfoundation.org/
   - Reviewed OPC 10000-1 full specification, its general architecture section and OPC UA core document profile.
   - Covers industrial information modelling, client/server services, PubSub, secure communication and interoperability.
3. `industry-743` — Joint OT Cybersecurity Asset Inventory Guidance
   - Official CISA PDF: https://www.cisa.gov/sites/default/files/2025-08/joint-guide-foundations-for-OT-cybersecurity-asset-inventory-guidance_508c.pdf
   - Reviewed the CISA-hosted joint guidance and matching FBI IC3-hosted copy.
   - Covers OT asset inventory, taxonomy, asset lifecycle, risk and vulnerability management.
4. `hydropower-151` — U.S. DOE Hydropower Supply Chain Report — Turbine Governors and Excitation Systems
   - Official report: https://www.energy.gov/sites/default/files/2022-02/Hydropower%20Supply%20Chain%20Report%20-%20Final.pdf
   - Reviewed the governor and excitation-system sections.
   - Covers turbine speed/power/frequency control, wicket-gate actuation, hydraulic power units and generator excitation.

### Existing record status reconciliation
- 10 existing records already carrying `verificationLevel: Manual primary-source review` were changed from the ambiguous `status: URL reachable` label to `status: Verified`.
- Their nested `urlCheck` fields, where present, remain the separate evidence for HTTP reachability.
- This is a metadata/status correction, not 10 newly researched resources.
- The 15 manually reviewed records now have consistent `status: Verified` and `verificationLevel: Manual primary-source review`.

## Audited database counts

- Total records: **1,334**
- New records added in this batch: **4**
- Newly manually verified entries added: **4**
- Existing records status-corrected/promoted to the Verified label: **10**
- Total records with manual primary-source review: **15**
- Duplicate IDs: **0**
- Duplicate normalized primary URLs: **0**
- Missing required core fields checked (id, name, department, type, url, description, status, lastChecked): **0**

### Department totals

| Department | Records |
|---|---:|
| Artificial Intelligence | 159 |
| Industry & Corporate Technology | 171 |
| Electrical Engineering | 126 |
| Hydropower Engineering | 151 |
| Mechanical Engineering | 114 |
| Civil Engineering | 135 |
| Electronics & Embedded Systems | 107 |
| Robotics & Automation | 119 |
| Software & Computer Science | 130 |
| Cloud, Networking & Cybersecurity | 122 |
| **Total** | **1,334** |

### Verification and URL state (separate measures)

| Measure | Records |
|---|---:|
| Manual primary-source review | 15 |
| Automated URL check — content not manually reviewed | 1,157 |
| Not verified | 162 |
| URL reachable (URL-check state) | 1,157 |
| Access restricted — manual review (URL-check state) | 95 |
| Needs attention — manual review (URL-check state) | 67 |
| Status = Verified | 15 |

Do not interpret URL reachability as content verification. The 162 `Not verified` records are not manually cleared. The nested URL-check state is retained separately from the content-verification label.

## Primary source pages checked
1. https://docs.nvidia.com/nemo/evaluator/
2. https://docs.nvidia.com/nemo/evaluator/get-started/install
3. https://docs.nvidia.com/nemo/evaluator/architecture
4. https://docs.nvidia.com/nemo/evaluator/nightly/get-started/quickstart
5. https://github.com/NVIDIA-NeMo/Evaluator
6. https://reference.opcfoundation.org/
7. https://reference.opcfoundation.org/specs/OPC-10000-1/full
8. https://reference.opcfoundation.org/specs/OPC-10000-1/4.2
9. https://profiles.opcfoundation.org/document/1
10. https://www.cisa.gov/sites/default/files/2025-08/joint-guide-foundations-for-OT-cybersecurity-asset-inventory-guidance_508c.pdf
11. https://www.ic3.gov/CSA/2025/250813.pdf
12. https://www.energy.gov/sites/default/files/2022-02/Hydropower%20Supply%20Chain%20Report%20-%20Final.pdf

**Unique primary-source URLs checked: 12.**

## Technical findings
- NeMo Evaluator provides a benchmark/environment registry, configurable solvers and scoring, multi-format results, statistical run comparison and policy-based quality gates. Its benchmark scores remain workload- and methodology-dependent.
- OPC UA's official specification describes platform-independent industrial data exchange, information models, ClientServer services and PubSub. It also defines security mechanisms; implementation still requires correct certificate, identity and network configuration.
- The joint OT asset-inventory guide treats a current asset inventory and OT taxonomy as foundational to risk identification, vulnerability management and defensible architecture.
- The DOE hydropower report describes governors as regulating turbine speed, power and frequency through water-flow/wicket-gate control, and excitation systems as regulating DC current supplied to generator rotor windings. The report is a 2022 supply-chain document, not a plant-specific OEM manual.

## Unresolved items and limitations
- Only 15 of 1,334 records currently have an explicit manual primary-source review marker. Most of the directory is not content-verified.
- 95 URLs have an access-restricted check state and 67 need attention; these require targeted manual review.
- This batch did not complete a fresh detailed electrical-protection vendor-manual review. Electrical Engineering remains a distinct division in the directory.
- No independent performance, cybersecurity certification, or legal standards-compliance audit was performed.
- The DOE report is useful system-level evidence but cannot replace current turbine, governor, excitation or generator OEM manuals for procurement or plant engineering.

## Next steps
1. Review electrical protection relays, IEC 61850 engineering files, substation automation and protection coordination using first-party manufacturer/standards sources.
2. Expand hydropower with turbine type/OEM manuals, governor and excitation product manuals, hydraulic transients, sediment and headworks guidance.
3. Continue industry research across MES/ERP/PLM/SCM, PLC/DCS/SCADA, digital twins and telecom/banking platforms.
4. Expand AI evaluation, speech/audio, recommender systems, embodied AI, edge inference and accelerator software.
5. Continue converting the 162 unverified and 162 URL-manual-review cases into documented manual review outcomes; do not infer verification from HTTP response codes.

## Repository state
- Database file: `data/resources.json`
- Total records after update: **1,334**
- Database update commit: `384a12f73ba29ebe936714701ed0581162d39268`
- Verification-status reconciliation commit: `80531ac3ae96057ba9b4ee0b05f956463693969a`
