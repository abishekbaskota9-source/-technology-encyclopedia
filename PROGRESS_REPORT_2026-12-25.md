# Technology Encyclopedia — Research Audit — 2026-12-25

## Scope
Finance & FinTech standards, API interoperability and cross-border payment infrastructure. The repository default-branch database was fetched and parsed before preparing additions.

## Changes published
- Added additive research delta: `data/research_delta_2026-12-25_finance.json`.
- New candidate records: 6 (finance-016 through finance-021).
- Existing Finance records observed in `data/resources.json`: 15.
- Existing base database records parsed: 1373.
- The additions remain in a separate delta file; they have NOT yet been merged into `data/resources.json` or the live website.

## Official primary sources manually reviewed on 2026-12-25
1. ISO 20022-1:2026 — https://www.iso.org/standard/20022-1
2. ISO/TS 23029:2020 — https://www.iso.org/standard/74353.html
3. FINOS FDC3 3.0 — https://fdc3-new.finos.org/docs/fdc3-standard
4. Berlin Group openFinance — https://berlin-group.org/standard/open-finance/
5. UK Open Banking specifications — https://standards.openbanking.org.uk/specifications/
6. BIS/CPMI API harmonisation report announcement — https://www.bis.org/media-releases/20241015-cpmi-reports-g20-fast-payment-system-interlinking-and-apis-provide-insights-and-recommendations

## Findings and caveats
- ISO 20022-1:2026 is Edition 3, published April 2026; full standard is paid, while the overview/preview is public.
- ISO/TS 23029:2020 remains current following review/confirmation in 2024; the page is an abstract, not a full implementation guide.
- FINOS FDC3 3.0 was adopted and released 26 October 2026; Agent Bridging is marked experimental.
- Berlin Group openFinance publishes framework artefacts under CC BY-ND; implementations and service coverage vary by participant/workplan.
- UK Open Banking specifications are jurisdiction-specific and should not be represented as globally applicable.
- BIS/CPMI API harmonisation material is recommendations/toolkit guidance, not a single mandatory global API standard.

## Audit counts for this run
- Primary-source pages manually reviewed: 6
- New Finance candidate records published in additive delta: 6
- Existing Finance records in fetched base: 15
- Base records parsed: 1373
- ID collision against fetched base: 0 for the six proposed IDs
- Canonical URL collision against fetched base: 0 for the six proposed canonical URLs (normalised trailing slash/case)
- Full cross-division duplicate audit after merge: not performed
- Main database merge and website deployment: not performed

## Next steps
1. Merge the six delta records into `data/resources.json` with a repository-side script after a fresh SHA check.
2. Run full schema, ID uniqueness, canonical URL and classification audits across all divisions.
3. Expand Finance beyond standards into banking cores, payments rails, market data, exchanges, risk, regtech, accounting, insurance and financial AI.
4. Verify existing Nepal finance candidates against each official site before changing their pending status.
5. Re-fetch the merged database and verify the website build/deployment before claiming the records are live.
