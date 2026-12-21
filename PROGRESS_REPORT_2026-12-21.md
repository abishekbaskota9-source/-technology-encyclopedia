# Technology Encyclopedia Progress Report — 2026-12-21

## Work completed
- Added `ai-334`: OpenTelemetry GenAI Semantic Conventions, the dedicated project for GenAI traces, metrics and events, including agent, tool, retrieval, MCP and evaluation instrumentation.
- Added `industry-749`: ANSI/ISA-62443-2-1-2024, the specific IACS asset-owner security-program standard.
- Existing broader OpenTelemetry and ISA/IEC 62443 records were retained; no duplicate canonical URLs were added.

## Primary sources checked
1. https://github.com/open-telemetry/semantic-conventions-genai
2. https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/README.md
3. https://opentelemetry.io/docs/specs/semconv/gen-ai/
4. https://www.isa.org/standard/isa-62443-2-1
5. https://www.isa.org/standards/isa-62443-series-of-standards

## Current database audit (computed from data/resources.json)
- Total records: **1352**
- ai: **163**
- industry: **177**
- electrical: **130**
- hydropower: **155**
- mechanical: **114**
- civil: **135**
- electronics: **107**
- robotics: **119**
- software: **130**
- cloud: **122**
- Manual primary-source review: **28**
- Automated URL check — content not manually reviewed: **1151**
- Other / not verified / needs attention: **173**
- Duplicate IDs: **0**
- Duplicate canonical URLs (case-normalized, trailing slash removed): **0**
- Missing core identity fields: **0**

## Verification notes and caveats
- OpenTelemetry's dedicated GenAI conventions cover inference, realtime inference, embeddings, agent creation/invocation, planning, tool execution, retrieval, MCP, A2A and evaluation. The documentation marks the conventions as **Development**; pin versions and check stability before treating them as a fixed contract.
- OpenTelemetry content capture for prompts, outputs, tool arguments/results and memory is explicitly opt-in. Review privacy, retention and access controls before enabling it.
- ANSI/ISA-62443-2-1-2024 is specifically for IACS asset-owner security-program requirements. ISA displayed USD 350 list price and USD 280 member price on the product page when checked on 2026-12-21. Prices can change; the full normative standard is paid.
- The new Part 2-1 product is distinct from the general ISA/IEC 62443 series overview; it does not itself establish certification or automatic compliance.

## Work not completed
- No broad crawl of all technology domains was completed in this run.
- The full legacy database has not been manually verified.
- Full enrichment of pricing, access, technical capabilities, official documentation and evidence remains outstanding for many legacy records.
- Website deployment was not checked or confirmed in this run; a GitHub commit alone does not prove the public Pages site has refreshed.

## Next steps
1. Review AI agent evaluation and observability implementations against OpenTelemetry GenAI conventions, including sensitive-content controls.
2. Expand OT cybersecurity coverage across asset-owner programs, supplier secure-development lifecycle, system security requirements, zones/conduits and patch management.
3. Continue electrical engineering research on IEC 61850, GOOSE, sampled values, protection testing and DER interoperability.
4. Expand hydropower OEM and plant-control coverage: governors, excitation, hydraulic transients, generator protection and SCADA.
5. Normalize legacy verification labels and rerun URL, canonical duplicate, required-field and evidence checks after each batch.
6. Check Pages workflow and confirm deployed website separately.

---
Generated from repository data and primary-source checks completed on 2026-12-21. Counts are computed from the dataset, not estimated.
