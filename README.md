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

## Run locally
This is a static website. From the repository folder run `python -m http.server 8000`, then open `http://localhost:8000`.

## Add a resource
Add a JSON object to `data/resources.json`. Required fields: `id`, `name`, `department`, `subcategory`, `type`, `url`, `description`, `status`, `lastChecked`. Optional fields: `docs`, `repository`, `uses`, `audience`, `tags`.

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

The directory currently contains 1,158 resource records across the 10 departments. Resource URLs and optional documentation/repository fields are stored as HTTP(S) links, and resource IDs and exact primary URLs are unique. The current data set is conservatively marked **Pending verification** until each destination and its current content has been individually checked. “Not yet verified” in the `lastChecked` field means no successful manual verification has been recorded; it is not a claim that a link is live. Recheck official ownership, destination availability, technical relevance, documentation quality, and pricing/access details before changing a record to a verified status.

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
