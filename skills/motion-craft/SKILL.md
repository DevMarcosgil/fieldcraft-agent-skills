---
name: motion-craft
description: "Use for page and product motion: apply a small set of hand-tuned patterns, consistent easing and duration tokens, and programmatic checks so animation supports comprehension instead of distracting from it."
---

> **Public edition.** Cleaned and generalized from a production skill library. Names, accounts, and machine details were removed; worked examples are illustrative unless a section presents them as a dated field record. Adapt thresholds, systems, and examples to your operation.

# Motion Craft

Motion is the difference between a page that looks generated and a page that looks built. This skill packages a small, proven set of vanilla motion patterns — the transitions.dev idea (motion design shipped as an agent-loadable skill), rebuilt clean-room for our stack: **no React, no Tailwind, no build step, no library installs.** Every pattern is hand-written CSS/JS using `transform` and `opacity` only.

## When this skill loads

- Any page build or redesign in our stack: fleet sites (static HTML), Your App surfaces (EJS/vanilla), Spaces and web artifacts.
- **Website Builder / study-first:** the pattern brief decides *what* sections exist and in what order; this skill is the motion layer on top. When a study-first brief is in play, load this skill before generating page markup.
- **Space builds:** load this skill for any Space with sections, cards, CTAs, or data — a Space with zero motion reads as a wireframe.

## The discipline (read before writing any motion)

Motion serves trust and comprehension. the owner's bar is premium, not generic — and premium motion is *restrained* motion.

1. **Motion answers a question.** Reveal = "there's more here." Counter = "this number is real." Button press = "that worked." If a pattern doesn't answer a question, cut it.
2. **Per-page motion budget:** at most **3 distinct motion types per page** (e.g. scroll-reveal + counters + call-bar entrance). More than that reads as a template demo, not a business.
3. **One hero motion, max.** The hero gets a single subtle treatment (slow drift or a fade-up cascade). Never two competing hero animations.
4. **Animate `transform` and `opacity` only.** Never animate `width`, `height`, `top`, `left`, or margins — layout thrash kills mobile performance and looks cheap.
5. **Durations:** micro-interactions 120–200ms; reveals 400–600ms; hero treatments 800ms+ but *subtle*. Easing: `cubic-bezier(0.22, 1, 0.36, 1)` (ease-out-expo feel) is the house curve.
6. **`prefers-reduced-motion` is not optional.** Every pattern in the reference ships with its reduced-motion fallback. If the user asked the OS to reduce motion, the page is still — no exceptions.
7. **Mobile-first.** Test at 390px. Hover effects must have a tap equivalent or be decorative-only; nothing essential hides behind hover.
8. **No motion that delays content.** Text is readable in the no-JS and pre-reveal state plan: reveal patterns start from a class added by JS (`js` class on `<html>`), never from CSS alone — a JS failure must never leave a blank page.
9. **Still is a valid choice.** Dense data tables, forms mid-task, and checkout flows stay still. Motion at the moment of decision (price, form submit) erodes trust.

## Pattern index

Full copy-paste code for each pattern is in **`references/patterns.md`** — open it when building; don't reconstruct patterns from memory.

| # | Pattern | Use it for | 
|---|---------|-----------|
| 1 | Scroll-reveal (IntersectionObserver) | Section entrances on marketing pages, proof strips, service lists |
| 2 | Hover/tap micro-interactions | Links, tiles, list rows — tactile feedback |
| 3 | Button + card states | Primary CTAs, service cards, pricing tiers |
| 4 | Page/section transitions | Page-load fade, tab/section crossfades |
| 5 | Animated counters | Stat strips (years, reviews, jobs) — count up once, on view |
| 6 | FAQ/accordion motion | FAQ sections — height animation done without layout thrash |
| 7 | Sticky call-bar entrance | Mobile call bar slides in after first scroll, then stays |
| 8 | Skeleton/shimmer loading | Async panels (dashboards, your app surfaces) while data loads |
| 9 | Subtle hero motion | Slow gradient drift / photo scale on hero — one treatment only |

## House style — your brand cover style (navy/amber)

Worked examples in the reference use the house palette so patterns drop straight into your flagship brand and fleet pages:

- Navy: `#0B1F3A` (primary surface), ink text `#10233B`
- Amber: `#F5A623` / CTA amber `#E8890C` (action color — buttons, underlines, counter numerals)
- Motion never introduces new colors; it moves the palette that exists.

## Integration points

- **Website Builder (study-first):** after the brief sets section order, apply Pattern 1 (reveal) to below-fold sections, Pattern 5 (counters) to any proof/stat strip, Pattern 7 (call bar) on mobile, Pattern 6 to FAQs. Respect the 3-type budget — the brief's job is structure, this skill's job is feel; don't let motion reorder or hide brief content.
- **Spaces / artifacts:** hero treatment (Pattern 9 or the reveal cascade), card states (Pattern 3), counters for any stats. Spaces are demos of the product — they should move like the product should.
- **Your App your app/the desktop shell surfaces:** Patterns 2, 3, 8 only — app surfaces are work tools; keep motion to feedback and loading states, no entrance choreography.

## Proof standard

A pattern ships in this skill only after it has run in a real page and been screenshot-verified at desktop and mobile widths. The demo page proving the current pattern set is linked in the version log below. When adding a pattern: build it into a test page, verify, then add it — never add unproven code to the reference.

## Version log

- v1.0 — 2026-12-23 — Created clean-room from the transitions.dev packaging idea (Shorts ingest 2026-12-23, rT3ApqZ1ztw). 9 patterns, all hand-written vanilla CSS/JS. Proof: demo page "Motion Craft — your flagship brand Demo" (slug `motion-craft-demo`) applies patterns 1, 3, 5, 6, 7, 9.
- Eval-or-delete check — 2026-12-23 — Planted task: build a your flagship brand section set (stat strip + 3 service cards + FAQ) with tasteful vanilla motion, run with-skill vs. plain model (outputs in the eval folder). With-skill won on programmatic checks: 0 layout-property animations (baseline: 1 — direct height animation), reveal start states JS-guarded so no-JS can't blank content (baseline: unguarded `opacity:0`, fails blank if JS dies), exact house palette navy/amber (baseline: invented colors), grid-rows accordion per pattern, motion held to the 3-type budget. Baseline matched on IntersectionObserver, counters, and basic reduced-motion. Verdict: **KEEP** — clear edge on discipline and house consistency, which is the skill's whole point.
