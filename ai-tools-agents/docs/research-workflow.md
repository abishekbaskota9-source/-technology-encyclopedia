# Research Workflow

1. Import the 341 records tagged `Still_Useful` from the existing source database. Preserve the original source ID and provenance.
2. Normalize names, vendor names, official domains and URLs.
3. Deduplicate by canonical product identity; keep alternate names in notes / aliases.
4. Screen out non-products, dead projects, directories and unsupported claims.
5. Locate official product, documentation, API, pricing, terms and integration sources.
6. Verify use cases and setup steps against documentation or a reproducible test.
7. Check regional availability for Nepal only where the provider publishes evidence or account / payment access can be tested.
8. Enter the evidence URLs, checked date, unknowns and limitations.
9. Assign a status using `verification-rules.md`.
10. Review the record for unsupported claims before publishing it to the canonical dataset.

## Batch control
Research in small, auditable batches. Every batch should include:
- input source IDs and count
- duplicates merged and why
- rejected candidates and reasons
- records promoted to Verified and their evidence
- unresolved checks and next actions
- commit SHA and date
