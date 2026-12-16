# Technology Encyclopedia — Progress Report (2026-12-16)

## Work completed
- Re-fetched the current `main` branch database before editing; source file SHA: `7d239d77153747a5379474fcd35927e7447185da`.
- Manually reviewed NVIDIA TensorRT-LLM current documentation and Triton serving guidance; updated existing record `ai-328`.
- Manually reviewed OPC Foundation's Part 14 PubSub specification and profile catalogue; updated the OPC UA family record `industry-742`.
- Added `industry-745`: OPC UA Part 14 — PubSub Specification.
- Added `electrical-839`: SEL-751 Feeder Protection Relay official documentation and IEC 61850 conformance materials.
- Rebuilt the complete JSON and checked duplicate IDs, normalized canonical resource URLs and required core fields.

## Counts from the actual JSON after this update
- Total records: **1338**
- Newly added records: **2**
- Existing records updated: **2**
- Manually primary-source reviewed records: **9**
- URL reachable (not content-verified): **1155**
- Access restricted — manual review: **98**
- Needs attention — manual review: **76**
- Duplicate IDs: **0**
- Duplicate normalized resource URLs: **0**
- Records missing required core fields: **0**

### Department counts
- ai: 160
- civil: 135
- cloud: 122
- electrical: 127
- electronics: 107
- hydropower: 151
- industry: 173
- mechanical: 114
- robotics: 119
- software: 130

## Primary sources reviewed
1. NVIDIA TensorRT-LLM documentation: https://docs.nvidia.com/tensorrt-llm/index.html
2. NVIDIA Triton LLM deployment guide: https://docs.nvidia.com/deeplearning/triton-inference-server/user-guide/docs/getting_started/llm.html
3. OPC Foundation Part 14 full specification: https://reference.opcfoundation.org/specs/OPC-10000-14/full
4. OPC Foundation Part 14 profile catalogue: https://profiles.opcfoundation.org/document/15
5. SEL-751 official documentation index: https://selinc.com/products/751/docs/

## Verification caveats and unresolved work
- HTTP reachability is not treated as content verification.
- OPC UA feature availability depends on the implemented specification parts, profiles, transport mappings and product conformance.
- SEL relay selection/settings require a project-specific protection study, grid-code review and commissioning tests.
- TensorRT-LLM deployment steps are version-sensitive; the current NVIDIA Triton guide identifies the legacy engine-build path as deprecated.
- Most legacy records still need individual evidence review, better industry/organization classification, pricing/access checks and a clear verification level.
- This update did not attempt to claim complete coverage of all requested technology subdomains.

## Next steps
1. Review electrical protection relays from additional manufacturers and IEC 61850 implementation guides.
2. Add hydropower OEM manuals for turbine governors, excitation, hydraulic transients and generator protection.
3. Expand enterprise coverage across ERP/MES/PLM/SCM, banking core platforms and telecom OSS/BSS using vendor documentation.
4. Continue AI evaluation, speech/audio, multimodal, edge inference and agent-security source reviews.
5. Audit and enrich the legacy records with canonical URLs, evidence, organization types, access/pricing caveats and manual verification.
