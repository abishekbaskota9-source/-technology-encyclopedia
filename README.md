# Technology Encyclopedia — Global Knowledge Platform

A bilingual (English / नेपाली) searchable directory of technology websites, engineering knowledge, tools, standards, documentation and open-source projects.

## MVP features
- 10 technology departments
- Search by resource name, use case, department and keywords
- Department and resource-type filters
- Resource detail panels with official links and verification status
- English / Nepali language toggle
- Responsive mobile and desktop layout
- JSON-based directory data; no backend dependency

## Departments
Artificial Intelligence; Industry & Corporate Technology; Electrical Engineering; Hydropower Engineering; Mechanical Engineering; Civil Engineering; Electronics & Embedded Systems; Robotics & Automation; Software & Computer Science; Cloud, Networking & Cybersecurity.

Detailed AI, Industry & Corporate, electrical, hydropower and other engineering subdomains are defined in [TECHNOLOGY_TAXONOMY.md](./TECHNOLOGY_TAXONOMY.md).

## Run locally
This is a static website. From the repository folder run `python -m http.server 8000`, then open `http://localhost:8000`.

## Add a resource
Add a JSON object to `data/resources.json`. Required fields: `id`, `name`, `department`, `subcategory`, `type`, `url`, `description`, `status`, `lastChecked`. Optional fields: `docs`, `repository`, `uses`, `audience`, `tags`, `industry`, `organizationType`, `access`, `pricing`, `pricingUrl`, `evidence`, `verificationNotes`.

Department IDs: `ai`, `industry`, `electrical`, `hydropower`, `mechanical`, `civil`, `electronics`, `robotics`, `software`, `cloud`.

## Editorial policy
- Prefer official product pages, documentation, standards bodies, government publications and project repositories.
- Check that links resolve and support the description before setting status to `Verified`.
- Record the actual review date. A date alone is not proof of verification.
- Be clear when standards, software or documents require payment or institutional access.
- Never invent capabilities, prices, standards clauses or technical specifications.
- Current entries are a starter set and remain marked **Pending**. This is not a claim that 1,000 resources have been researched or verified.

## GitHub Pages
The workflow in `.github/workflows/pages.yml` deploys the static site after a push to `main`. In repository Settings → Pages, select **GitHub Actions** as the source. Ensure Actions are permitted to deploy Pages.

## Roadmap
Expand each department with sourced records, deeper subcategories, technical explainers, practical how-to guides and a repeatable verification process. A secure editorial/admin system can be added after the data model and content-review workflow are established.

No license has been selected yet; add one before accepting external contributions or reuse.

## Verification status and directory audit

The directory contains 1,198 resource records across the 10 departments as of 2026-12-01. In the 2026-12-01 review batch, 32 first-party resources were added and 5 existing records were promoted to **Verified** after their official pages or documentation were reviewed. The current totals are **37 Verified** and **1,161 Pending verification**. Resource IDs and exact primary URLs are unique. “Not yet verified” in `lastChecked` means no successful source review has been recorded; it is not a claim that a link is live. Recheck official ownership, destination availability, technical relevance, documentation quality, and pricing/access details before changing a record to a verified status.

Automated structural checks do not prove that every external website is reachable or that its content is current. Duplicate root domains can occur when a single organization has relevant resources in more than one department; exact duplicate primary URLs are not retained.

## AI development workbench

The AI Workbench section and directory include eight external projects/services for agent planning, persistent memory, generative UI, native macOS app development, SEO, web retrieval and interface design:

- Elephant-Goldfish — https://github.com/google/elephant-goldfish-model
- Honcho — https://github.com/plastic-labs/honcho
- OpenUI — https://github.com/thesysdev/openui
- BAMA — https://github.com/daveebbelaar/bama (macOS-specific)
- Claude SEO — https://github.com/AgriciDaniel/claude-seo
- Exa — https://exa.ai/ (external API/service; review current pricing and limits)
- Hallmark — https://github.com/Nutlope/hallmark
- MotionSites Claude Skill — https://github.com/Motionsites-AI/claude-skill

These are curated resources and workflow guidance, not active API connections. Each integration requires its own setup, permissions and (where applicable) API credentials. The suggested process is Plan → Research → Build → Test → Human approval → Publish. Do not publish unreviewed AI-generated facts or code.


## Verification batch — 2026-12-01

- Total records: **1,198**
- Added in this batch: **32**
- Existing records updated from Pending to Verified: **5**
- Verified records: **37**
- Remaining Pending verification: **1,161**
- Unique official evidence URLs referenced by the new and promoted records: **56**

The batch spans all 10 departments. Each new record includes an official primary URL, a concise function/use description, intended audience, industry and organization type, access/pricing caveats, evidence URLs and a verification note. The UI now searches these metadata fields and displays them in each resource detail panel.

A source review confirms that the cited first-party page or official documentation supports the resource description. It does **not** imply a full security audit, independent product benchmark, legal standards interpretation, or exhaustive verification of every URL in the 1,198-record directory. ROS 2's generated documentation host denied automated access during this check; the official ROS 2 documentation source repository was used as primary evidence and the host remains a manual follow-up check.
