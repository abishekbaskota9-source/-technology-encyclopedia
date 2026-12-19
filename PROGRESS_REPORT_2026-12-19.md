# Technology Encyclopedia Progress Report — 2026-12-19

## Work completed

Research focused on AI model optimization, AI risk governance, power-utility automation, and hydropower plant information modelling. This run used official NIST, PyTorch and IEC primary documentation.

### New records added: 3

| ID | Resource | Division | Primary evidence |
|---|---|---|---|
| ai-332 | TorchAO — PyTorch-native model optimization and quantization | AI | https://docs.pytorch.org/ao/ |
| hydropower-154 | IEC 61850-7-410:2026 — Hydroelectric power plant information model | Hydropower | https://webstore.iec.ch/en/publication/67492 |
| hydropower-155 | IEC TR 61850-7-510:2021 — Hydropower plant modelling concepts and guidelines | Hydropower | https://webstore.iec.ch/en/publication/67697 |

### Existing records updated: 3

| ID | Update |
|---|---|
| ai-325 | Re-reviewed NIST AI 600-1 publication page and PDF; changed verification to manual primary-source review. |
| verified-20261201-001 | Re-reviewed NIST AI RMF page; added the 2026-04-07 critical-infrastructure profile concept-note status and clarified it is not a finalized rule. |
| electrical-837 | Re-reviewed IEC TR 61850-1-1:2026 catalogue record; confirmed corrected version, publication date, scope and listed price. |

## Technical findings

- NIST AI 600-1 is a cross-sector voluntary profile for managing generative-AI risks across the lifecycle; it is not a certification or law.
- NIST's AI RMF page reports a 2026-04-07 concept note for a Trustworthy AI in Critical Infrastructure profile. The concept note must not be represented as a finalized profile.
- TorchAO is the PyTorch-native destination for current quantization and model optimization workflows. PyTorch's legacy quantization documentation points users toward torchao; performance and supported paths depend on model, hardware and backend.
- IEC 61850-7-410:2026 is the current third edition for hydroelectric power station logical-node classes and plant automation information modelling.
- IEC TR 61850-7-510:2021 explains practical modelling concepts and application of IEC 61850 logical nodes to complex power-plant functions, including variable-speed pumped storage.
- IEC TR 61850-1-1:2026 is an overview technical report for the power utility automation series, not a product certification.

## Sources checked

Ten unique official documentation/publication pages or files were reviewed:
1. NIST AI RMF landing page — https://www.nist.gov/itl/ai-risk-management-framework
2. NIST Generative AI Profile publication page — https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence
3. NIST AI 600-1 PDF — https://nvlpubs.nist.gov/nistpubs/AI/NIST.AI.600-1.pdf
4. TorchAO documentation — https://docs.pytorch.org/ao/
5. TorchAO quantization API — https://docs.pytorch.org/ao/stable/api_reference/api_ref_quantization.html
6. TorchAO quantization overview — https://docs.pytorch.org/ao/stable/contributing/quantization_overview.html
7. PyTorch legacy quantization migration note — https://docs.pytorch.org/docs/main/quantization
8. IEC 61850-7-410:2026 — https://webstore.iec.ch/en/publication/67492
9. IEC TR 61850-7-510:2021 — https://webstore.iec.ch/en/publication/67697
10. IEC TR 61850-1-1:2026 — https://webstore.iec.ch/en/publication/105222

## Database audit after update

- Total resources: **1,348**
- AI: **161**
- Industry & Corporate: **176**
- Electrical Engineering: **129**
- Hydropower: **155**
- Mechanical Engineering: **114**
- Civil Engineering: **135**
- Electronics & Embedded: **107**
- Robotics & Automation: **119**
- Software & Computer Science: **130**
- Cloud & Cybersecurity: **122**
- Manual primary-source review level: **23** (16 status Verified + 7 status Manually verified)
- URL reachable, content not manually reviewed: **1,151**
- Access restricted — manual review: **98**
- Needs attention — manual review: **76**
- Duplicate IDs: **0**
- Duplicate canonical URLs: **0**
- Missing core identity fields (ID, name, department, URL, type): **0**

Verification-level counts are not the same as status labels. A reachable URL alone is not treated as manual content verification.

## Unresolved items and caveats

- 1,325 records remain outside the manual primary-source review level.
- Some standards are paid publications; catalogue metadata and abstracts do not substitute for access to the complete normative text.
- TorchAO backend and accelerator support must be checked against each target hardware/software stack.
- NIST's critical-infrastructure AI profile remains a concept-note item in this review; watch for draft and final releases.
- Access and pricing are recorded only where the reviewed official source exposes them; prices can change.

## Next steps

1. Review turbine governor and excitation OEM documentation from ANDRITZ, Voith, GE Vernova and other primary manufacturers.
2. Expand electrical protection coverage: IEC 61850 engineering, sampled values, GOOSE, relay testing, arc-flash and power-quality systems.
3. Expand AI coverage: model evaluation, speech/audio, multimodal benchmarks, agent security, MLOps and edge inference.
4. Expand Industry & Corporate coverage: ERP, CRM, SCM, PLM, MES, core banking, telecom OSS/BSS and enterprise data platforms.
5. Continue record-by-record evidence enrichment and normalize verification status labels without promoting URL-only checks.

## Repository change

Database update commit: `d9a46d71c0ca3242804599cd7cc972517065b34e`

