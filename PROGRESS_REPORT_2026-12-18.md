# Technology Encyclopedia — Progress Report — 2026-12-18

## Work completed

- Re-fetched the repository's current `data/resources.json` before editing.
- Reviewed official product/specification documentation from ANDRITZ, Voith, Siemens, SAP, IEC and ABB.
- Added seven resources after canonical-URL and name checks found no existing matches:
  - `hydropower-152`: ANDRITZ digital turbine governor and hydraulic power unit.
  - `hydropower-153`: Voith HyCon Go digital turbine governor.
  - `industry-746`: Siemens Opcenter manufacturing operations management.
  - `industry-747`: SAP Digital Manufacturing.
  - `industry-748`: SAP Product Lifecycle Management.
  - `electrical-840`: IEC TS 60255-216-1:2025 digital protection interface.
  - `electrical-841`: ABB Relion 611 protection and control relay family.
- Every new record includes description, use cases, audience, domain/industry, organization type, access/pricing caveats, documentation/evidence URLs, verification date and trust notes.
- Re-fetched the updated database after commit and recalculated structural counts.

## Audited counts from committed JSON

| Measure | Count |
|---|---:|
| Total resources | 1345 |
| Newly added and manually reviewed | 7 |
| Existing records updated | 0 |
| Manual primary-source review (verificationLevel) | 17 |
| Automated URL check — content not manually reviewed | 1154 |
| Not verified | 174 |
| URL reachable status | 1154 |
| Access restricted — manual review | 98 |
| Needs attention — manual review | 76 |
| Verified status | 10 |
| Manually verified status | 7 |
| Duplicate IDs | 0 |
| Duplicate normalized canonical URLs | 0 |
| Missing required core fields (id, name, department, url, description, status, lastChecked) | 0 |

## Division totals

| Division | Records |
|---|---:|
| Artificial Intelligence | 160 |
| Industry & Corporate Technology | 176 |
| Electrical Engineering | 129 |
| Hydropower | 153 |
| Mechanical Engineering | 114 |
| Civil Engineering | 135 |
| Electronics & Embedded | 107 |
| Robotics & Automation | 119 |
| Software & Computer Science | 130 |
| Cloud & Cybersecurity | 122 |
| **Total** | **1345** |

## Primary sources checked

1. https://www.andritz.com/products-en/hydro/products/automation-hydropower/turbine-governor-hydraulic-power-unit
2. https://www.andritz.com/products-en/environment-and-energy/products/automation-hydropower/automation-solutions
3. https://www.voith.com/corp-en/products-services/hydropower-components/automation/hycon-go.html
4. https://www.voith.com/corp-en/hydropower-components/automation.html
5. https://www.siemens.com/en-gb/products/opcenter/
6. https://www.siemens.com/en-gb/solutions/manufacturing-execution-system-mes/
7. https://www.siemens.com/en-gb/products/opcenter/execution/process/
8. https://www.sap.com/products/scm/digital-manufacturing.html
9. https://www.sap.com/products/supply-chain-management/manufacturing.html
10. https://www.sap.com/PLM
11. https://help.sap.com/docs/sap-teamcenter-by-siemens/about-sap-teamcenter-by-siemens/about-sap-teamcenter-by-siemens?locale=en-US&state=PRODUCTION&version=2506
12. https://webstore.iec.ch/en/publication/77735
13. https://new.abb.com/medium-voltage/digital-substations/relion/relion-611-series
14. https://new.abb.com/medium-voltage/digital-substations/protection-relays
15. https://new.abb.com/medium-voltage/digital-substations/ds-range-a-z

## Technical findings and caveats

- ANDRITZ and Voith governor documentation covers speed/power regulation, operating modes and plant automation interfaces. Exact functionality depends on turbine type, project design and supplied configuration.
- Siemens Opcenter is a manufacturing operations management portfolio; the MES layer covers production execution, tracking, quality and shop-floor visibility.
- SAP Digital Manufacturing is presented as SAP's cloud MES direction. SAP's own documentation says SAP Manufacturing Execution and Manufacturing Integration and Intelligence are being retired, with SAP ME 15.5 as the final release; legacy installations need a migration review.
- SAP PLM is a broad product-lifecycle portfolio. The SAP Teamcenter help portal is a separate integrated solution and is not evidence that all Teamcenter features are included in every SAP PLM license.
- IEC TS 60255-216-1:2025 covers protection functions using digital communications, including sampled values, GOOSE and time synchronization. IEC Webstore showed CHF 475 for the base publication at the time reviewed; the price may change.
- ABB Relion 611 feature availability varies by relay variant and communication module.

## Unresolved items

- 1328 records remain outside the manual primary-source review category.
- URL reachability is not proof of technical content verification.
- Access-restricted and needs-attention resources require manual access or replacement evidence.
- Optional metadata completeness (pricing, organization type, intended users, documentation and evidence) still needs a systematic audit across legacy records.
- No live Pages deployment status was checked in this run.

## Next steps

1. Continue with hydropower generator excitation, protection, governor tuning and hydraulic-transient documentation from OEMs and standards bodies.
2. Expand electrical protection with IEC 61850 engineering guides, sampled-value testing and digital substation conformance documentation.
3. Expand corporate coverage across ERP, CRM, SCM, banking core systems, telecom OSS/BSS and enterprise ITSM.
4. Continue AI coverage for speech/audio evaluation, recommendation systems, edge inference, model governance and agent security.
5. Normalize status labels and verificationLevel so manual verification counts cannot be confused with URL-check counts.
6. Keep all counts recalculated from the committed JSON rather than inferred from previous reports.
