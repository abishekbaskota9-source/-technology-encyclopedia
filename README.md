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