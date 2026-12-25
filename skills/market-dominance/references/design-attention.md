# Layer 5 — Design & attention: what the surfaces must do

**Job of this layer:** state the *requirements* design must satisfy for dominance — then route the work. This layer writes no CSS and picks no fonts: brand look lives in your brand copy system files, trust rules in your trust-design reference, attention audits in your attention-audit reference, aesthetic direction in `design-system reference`, static art in your static-art workflow. A design requirement that no execution skill can check is a wish — every requirement below names its check.

## Requirement 1 — Trust at first fixation

**The idea (3 lines):** A homeowner decides in the first screen whether this is a real, safe operator or a risk. The first fixation must land on proof — a real face or real work, the rating, the licence, the town name — not on a slogan. `home-service-trust-design` **outranks** every other design input on trust cues; where beauty and proof fight, proof wins the hero and beauty gets the rest of the page.

**The check:** `attention-heatmap` on the flagship page (desktop 1440 + mobile 390, goal stated: "the visitor calls or books") — the top-3 predicted zones must include a proof element, and the CTA must be seen in the first scan, not after it.

**Fleet example:** the Dec 15 your CRM flagship redesign — the old page's only hot pool was a headline + a "Sign in" pill, with ~4,000px of text decaying below it and the real ask (the assessment) present only as a grey text line. The redesign put the amber "Book the free assessment" CTA and a real jobsite photo with the board's approval gate *shown* into the hot zone: five predicted hot pools instead of one. That's this requirement, applied to a SaaS page — the same geometry governs a roofer's homepage.

## Requirement 2 — One page, one job

**The idea (3 lines):** Every page exists to move one buyer in one cell to one action. Pages that try to sell every service to every town convert like it. The micro-page pattern (service × town pages on the money domain — the owner's Dec 15 rule: micro-sites become pages) is this requirement at scale: each page's job is its cell, its proof is that cell's proof, its CTA is that cell's next step.

**The check:** for any page, answer in one breath: which cell, which buyer moment, which single action? A page that needs two breaths gets split or cut. Page recipes and their jobs live in `website-copy-system/references/page-recipes.md`.

## Requirement 3 — Premium is a trust signal, not a taste

**The idea (3 lines):** His standing bar — premium, eye-catching; plain/generic is rejected — is economics, not vanity: in a cell where rivals' sites look like 2015 templates, a visibly serious site is itself proof of the operation's seriousness, and it raises the price the buyer expects (supporting Layer 3's mid-pack-not-cheapest rule). House styles are settled assets (proposal Cover 3 — navy/amber; [Your Company] — black/burnt-orange; [Your Company]'s live Field Manual system) — reuse the brand file, never re-litigate per build.

**The check:** the brand file exists and the build loaded it (`website-copy-system`); a page that could belong to any contractor in any state fails — swap test again, at the visual level.

## Requirement 4 — Design for the citation, not just the click

**The idea (3 lines):** Pages now serve two readers: the human (attention, trust, CTA) and the engine assembling an answer (quotable facts, quick-answer blocks, schema). A page that wins the click but can't be quoted loses the AI-answer cell even with traffic. The machine layer stays factual and price-complete (Layer 3 doctrine) while the human layer sequences price late — both are design decisions, made on purpose, per page.

**The check:** `AEO playbook/references/site-standard.md` — quick-answer block under the H1, schema stack parses, llms.txt carries the facts the page wants quoted.

## What this layer produces

A one-page design brief per launch/redesign: the flagship page's goal (for the heatmap), the proof elements that must sit in the first screen, the brand file to load, the pages and their single jobs, and the two checks (heatmap before traffic; site-standard audit after build) with their owners. Briefs ride along with the Layer 4 launch file set.
