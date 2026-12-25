# Fieldcraft Agent Skills

**Production-tested AI agent skills for operators, agencies, and service businesses — written from real work, cleaned for public use.**

Most agent skills are prompt collections written for demos. This collection is the opposite: each skill began as an operating procedure inside a working multi-business operation — roofing and field services, local marketing, real-estate operations, and an AI-built software platform — and earned its place by being used, corrected, and re-verified in production. The public editions keep the field knowledge and remove the private machinery: names, accounts, machine paths, client details, and internal pricing are gone; the judgment is intact.

## Who this is for

- **Service-business operators** who want agent workflows for pricing, lead intake, dispatch, reviews, local SEO, and market expansion that respect real-world constraints.
- **Agencies and consultants** packaging AI implementation for clients without inventing proof or giving away the paid deliverable.
- **Agent builders** who need disciplined methods for turning websites into APIs, improving skills with evals, keeping knowledge current, and shipping software with a small AI dev team.

## Flagships

| Skill | What it does | For |
|---|---|---|
| `site-to-api` | Turn a logged-in web app into a mapped, verified API client | SaaS operators and agent builders |
| `three-checks` | Kill fake strategy before it hardens into copy or plans | Founders, marketers, and strategists |
| `deepen-the-task` | Turn a shallow request into the professional version of the job | Operators delegating complex work to AI agents |
| `browser-work-discipline` | Route browser work to the right signed-in session the first time | Agent operators using multiple browsers and accounts |
| `frontier-run` | Keep an agent library current with dated, verified frontier evidence | AI operators maintaining skills and doctrine |
| `skill-improvement-loop` | Improve one skill at a time with evals, never vibes | Skill authors and agent-system operators |
| `missing-input-live-check` | Prove an account or credential is really missing before calling it a blocker | Operators managing launches, accounts, and credentials |
| `service-job-pricing` | Price service jobs from burdened labor, materials, and margin math | Home-service and field-service operators |
| `full-gambit` | Turn one prospect into a researched, paid-unlock opportunity | Agencies and B2B service sellers |
| `review-engine` | Reactivate past customers into compliant review requests | Local service businesses |
| `app-dev-team-spec-lead` | Freeze the spec before anyone builds the wrong thing | Product and engineering teams |
| `app-dev-team-architect` | Design data, state, and failure behavior before code | Software architects and senior builders |
| `app-dev-team-qa-gates-engineer` | Prove the build works — and prove the proof can fail | Engineering teams that ship with AI agents |
| `app-dev-team-compliance-security-reviewer` | Put compliance and security checks inside the path, not beside it | Teams building outreach, data, or third-party integrations |
| `app-dev-team-data-enrichment-engineer` | Enrich lists cheapest-source-first with every cent accounted | Growth, RevOps, and data teams |

## The full collection

40 skills are included. Browse [`CATALOG.md`](CATALOG.md) for the complete index with tiers and one-line hooks, or open any folder under [`skills/`](skills/) — each skill is self-contained in its own folder with a `SKILL.md` and a short `README.md`.

## Install

### Claude Code / agent runtimes that read SKILL.md folders

Copy any skill folder into your skills directory, keeping the folder name unchanged:

```bash
git clone https://github.com/DevMarcosgil/fieldcraft-agent-skills.git
cp -r fieldcraft-agent-skills/skills/site-to-api ~/.claude/skills/
```

Install one skill or the whole set — there are no cross-skill dependencies you must satisfy first; where a skill mentions a companion, it says what role that companion plays so you can substitute your own.

### Read-first use

Every `SKILL.md` also works as a plain operating manual. If your agent does not load skills, paste the relevant sections into your system prompt or project instructions and adapt the examples.

## How these were cleaned

- Personal identifiers, client names, job codes, property addresses, account emails, and machine-specific paths were removed or replaced with placeholders.
- Internal pricing and rate cards are never published. Money figures in examples were replaced with `[amount]` or rewritten as method; the pricing *method* is the content.
- Worked examples are generalized. Sections labeled as field results describe real production outcomes in anonymized form; nothing here uses invented testimonials or borrowed proof.
- Each skill was security-scanned with SkillSpector before staging (scores are recorded in the collection report maintained by the author).

## License

MIT — see [`LICENSE`](LICENSE). Use the skills in your own operation, adapt them, and build on them. If a skill folder contains a file with its own license or attribution note, that note governs that file.

## Provenance

These skills were developed by a solo operator running service businesses and an AI operating system in Kentucky, USA, and refined through daily production use in December 2026. They are published so other operators can start from field-tested procedure instead of blank prompts.
