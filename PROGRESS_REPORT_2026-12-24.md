# Technology Encyclopedia — Research Audit — 2026-12-24

## Scope of this run
Focused primary-source research for AI inference infrastructure and industrial field-level interoperability. The existing repository database was fetched from the default branch and inspected. The current JSON contains prior records through AI-336, INDUSTRY-751 and HYDROPOWER-156. This run does not claim that the entire encyclopedia has been reverified.

## Changes prepared
- New record: AI-337, NVIDIA Dynamo v1.8.0 version-specific release notes.
- New record: INDUSTRY-752, OPC UA FX UAFX v1.01.00 release-candidate registry package.
- Existing record requiring enrichment: INDUSTRY-751 should link to the exact v1.01.00 registry package at https://profiles.opcfoundation.org/documentversion/278. The new INDUSTRY-752 record preserves that package as a separately searchable versioned artifact rather than silently overwriting the broader UAFX initiative record.

## Primary sources checked on 2026-12-24
1. NVIDIA Dynamo v1.8.0 release notes: https://docs.nvidia.com/dynamo/latest/reference/releases/v1-8-0
2. NVIDIA Dynamo known-issues register: https://docs.nvidia.com/dynamo/reference/releases/known-issues
3. NVIDIA Dynamo release index: https://docs.nvidia.com/dynamo/latest/reference/releases
4. OPC Foundation UAFX v1.01.00 registry entry: https://profiles.opcfoundation.org/documentversion/278
5. OPC Foundation UAFX Controller-to-Device announcement: https://opcfoundation.org/news/press-releases/opc-ua-fx-extends-unified-industrial-communication-from-controllers-to-field-devices/

## Verified technical findings
### NVIDIA Dynamo v1.8.0
- General availability: 17 December 2026.
- Release notes report 746 merged PRs and 152 contributors.
- Sidecar is no longer experimental for vLLM, SGLang and TensorRT-LLM.
- Router can account for prefixes held in CPU memory.
- Planner can replay recorded traffic to retune deployments.
- TensorRT-LLM can place image encoding on separate workers.
- Release notes list 32 breaking changes and 26 known issues; operators should review migration guidance and the known-issues register before production rollout.
- Compatibility details include updated SGLang, TensorRT-LLM, vLLM and CUDA versions.

### OPC UA FX UAFX v1.01.00
- Official registry lists version 1.01.00 as Release Candidate, publication date 20 November 2026.
- Registry package includes Parts 10000-80, -81, -82, -85, -86 and -88 plus NodeSet material; Part 84 is described separately.
- Review ZIP is 76.41 MB and restricted to paid OPC Foundation members.
- Comment period ends 19 January 2027; opt-out claims review ends 18 February 2027.
- This is a release candidate, not a final adopted standard.

## Auditable counts for this run
- Official primary-source pages reviewed: 5
- New candidate records prepared: 2
- Existing records explicitly marked for enrichment: 1 (INDUSTRY-751)
- Records in the fetched base database: not recounted in this run; the JSON response was too large for a complete independent record-level audit in this execution.
- Duplicate-ID and canonical-URL checks across the full database: not completed in this run.
- Full-site deployment status: not checked.

## Remaining work / blockers
The full resources.json is very large. A safe full-file rewrite through the GitHub contents API requires the complete file content and current blob SHA. The fetched response was truncated in the tool output, so replacing the entire database would risk data loss. The two verified additions are therefore published as a separate additive delta file. A merge/rebuild job should incorporate the delta into resources.json and update INDUSTRY-751 evidence without deleting existing records.

## Next steps
1. Merge the additive delta into data/resources.json using a repository-side script or CI job.
2. Run schema validation, ID uniqueness, canonical URL normalization and division-count checks over the complete merged file.
3. Re-fetch the merged JSON and verify the two new IDs.
4. Inspect the Pages workflow and confirm deployment before claiming the public website is current.
5. Continue manual primary-source review, especially Industry & Corporate, Electrical Engineering and Hydropower.
