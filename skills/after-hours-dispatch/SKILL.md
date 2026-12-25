---
name: after-hours-dispatch
description: "Use to run after-hours intake and dispatch: triage urgency in a short call sequence, respect safety limits, price and schedule callouts transparently, and hand the day team a complete record."
---

> **Public edition.** Cleaned and generalized from a production skill library. Names, accounts, and machine details were removed; worked examples are illustrative unless a section presents them as a dated field record. Adapt thresholds, systems, and examples to your operation.

# After-Hours Dispatch

Distilled Tier 1 version. Full original text (all verbatim scripts/clauses): `references/full-source.md` · `references/response-clock-clauses.md` · `references/example-state-trade-limits.md`.

**Scope: not roofing** — a night roof leak is stabilized from inside; the roof scope goes to the roofing brand. Rates: `service-job-pricing`. **Every figure here is a PLACEHOLDER `[[P1]]…[[P8]]` or DEMO number — none is the company's rate; a DEMO number on a quote is a defect.**

## 1. The four clocks

Never quote a response number without naming which clock it starts/stops. Real contracts: GSA critical — live voice ≤1 hr, on site ≤4 hrs, repair complete ≤16 hrs · DC DGS standard — phone ≤3 hrs, on site 72 hrs scheduled; emergency — on site ≤2 hrs · Hyattsville — on site ≤4 hrs to assess · UMaine — on site ≤2 hrs most trades.
Rules: **response time is priced per trade, not per company** (UK-2541-26 asks it per trade block beside per-trade labor columns) · **missing the window re-prices the call** (Hyattsville pays the regular rate on a missed 4 hrs).

## 2. Standing setup (in daylight)

**Named contacts** (UK-2541-26 §4.8 — name, phone/email, hours): normal-hours · after-hours/emergency · accounting. DC DGS adds a scored **Dispatcher** role.
**Channel:** no sourced ranking exists; score any channel on four sourced outcomes — live human acknowledgement ≤1 hr (GSA) · named after-hours person with stated hours (UK) · 24/7-reachable PM (DC DGS) · body on site inside the window. Voicemail **fails** the live-voice test; cell-forwarding fails when the one person sleeps.
**Rotation:** FLSA 29 CFR 785.17 — on-call time too restricted to use for your own purposes **is working time**; merely leaving word where you can be reached is not. Tighter window/radius → closer to compensable. No window/radius is set here (undecided) — worth one paid hour of an employment lawyer in your state before the first contract.
**Account card (one page/building):** address · building contact + after-hours cell · **who can authorize money, up to what** · standing NTE · access method · alarm company + passcode · badging status · utility shutoffs · elevator + fire alarm contractors · trade exclusions.

## 3. The call — 90 seconds

Life safety, triage, then commerce. **Open:** "[Company], this is [name]. I'm the on-call. Tell me what's happening."
**1. Life safety:** "Anyone hurt, trapped, or in danger?" · "Gas or smoke smell, or anything sparking/arcing?" · "Anyone in an elevator?" · "Anyone dizzy, nauseous, headache — more than one person feeling it?" (CO screen, §5). **Any yes → hang up, call 911, call back from outside.**
**2. What/where:** address + suite · what's doing what, since when · getting worse?
**3. Containment (decides tonight vs. morning):** "Can it be shut off or isolated? Where is the shutoff — comfortable closing it if I walk you to it? What is it damaging right now?"
**4. Who pays:** name + callback · "Authorized to approve this, or do I need someone else tonight?" · PO/WO + NTE.
**5. Getting in:** entry + who meets the tech · alarm procedure · written-permission requirement?
**6. Read back, then commit:** address, problem, damage, greeter, approver — "On site by [time]; I'll call if that changes; I'm texting you this summary now." The read-back starts the record §§7/9 depend on.
**Log fields:** timestamp · caller + callback · site/suite · trade · symptom · started when · isolated Y/N · what's damaged · access · greeter · authorizer + title · PO/WO # · NTE · promised time · dispatched tech.

## 4. Triage

Test (DC DGS): an emergency "cannot wait for the resumption of Normal Working Hours." **Can this wait without getting worse, costlier, or unsafe?**
- **911 first, then §5, then dispatch:** hurt/trapped; gas, smoke, arcing.
- **Gas odor/struck line:** caller out, 911, utility — **no dispatch until the utility clears it.**
- **Suspected CO:** everyone out, 911 + utility, **no entry until metered.**
- **Standing water + energized gear:** nobody enters; utility/licensed electrician kills it from outside the water.
- **Active water, can't isolate:** roll now. **Isolated/contained:** usually first light (photo confirms).
- **No heat, occupied, freezing:** roll to assess, screen CO, protect pipes — repair goes to a licensed HVAC contractor (§6); no relighting pilots, no unvented heaters indoors.
- **No cooling, unoccupied, mild:** next business day, in writing. **Total power loss, occupied:** roll to assess/coordinate, not open gear. **Partial power:** first light unless life safety.
- **Fire alarm impaired:** roll to assist + raise the fire-watch duty (§5); panel work is the alarm contractor's.
- **Sprinkler leaking/activated:** protect contents, roll the licensed fire contractor + monitoring company. **Never close, drain, cap, restart, silence, or reset.**
- **Elevator entrapment:** §5. **Broken door/glass, building open:** roll now (board-up). **Roof leak:** contain from inside, refer — **nobody on a roof at night.** **Say the no in writing tonight** — a logged deferral is a defense; a silent no is an SLA miss.

## 5. Hazard stop-lines (exact scripts in full text)

- **Gas:** no sparks (phone, switches, appliances, flashlights), get out, call 911 + utility from a safe location. your service area: your gas utility [your gas utility emergency number]. **your service area/your county utility + number NOT VERIFIED — confirm onto the account card before printing anywhere.** No tech enters until the utility clears it.
- **Electrical (OSHA 1910.333 — de-energize before work; only qualified persons on un-de-energized parts):** **one** breaker reset, only if nothing at the load smells burnt, is scorched or wet — **trips again, it stays off**. Lamp in kind only. Stop at opening a panel, removing a cover, altering a circuit. Water + energized gear = full stop.
- **Elevator:** talk to passengers, roll the service contractor, 911 on medical distress, stay off doors/out of the pit. Improper exiting injures more people than malfunctions; if the contractor responds within 30 minutes, attempt no removal absent an emergency.
- **Fire impairment:** **never impair a fire system** — sprinkler close/drain/cap/restart is licensed work ([state statute], maintenance included); panel work is the alarm contractor's. Raise the customer's duties **before** anything closes: NFPA 101 thresholds (2012-edition SOP figures — alarm out >4 hrs/24 → AHJ notified + evacuation or approved fire watch; sprinklers out >10 hrs/24 → fire watch; notify fire department past 4 hrs and on restoration). 🔴 **Your state may adopt different editions** ([state regulation]) — re-verify before printing; use the concept tonight. End the conversation with: who walks the fire watch tonight, and who notifies the fire department — nothing closes until both are answered.
- **Digging (your state's Damage Prevention Act):** stop work, notify the damaged facility's operator; hazard → public safety agencies; gas/hazardous-liquid leak → 911. Hand-dig only within 24″ of a marked facility; **do not treat a 2am water break as an automatic 811 exemption.**
- **CO:** odorless; trigger = symptoms in 2+ people easing outside. Everyone out incl. pets, 911 + utility from outside. **No entry until fire/utility metering clears it. No unvented combustion heater indoors as a stop-gap.** No ppm threshold is stated — none was verified.
- **Alone at 2am (company rules):** no roofs at night · ladder/height work = daylight, two people, or neither · pits/vaults/sumps/tanks/manholes/crawl spaces — **do not enter** · no hot work at night in an occupied building, never while fire systems are impaired · needs lockout/tagout + solo = it waits · arrival + departure texts to dispatch/owner; missed departure check inside the owner-set interval `[[INPUT]]` = call the site, then 911 · "I'm too tired to do this safely" is a complete answer.

## 6. Example-state trade stop-lines — licensing does not relax at night

No emergency lane exists for the unlicensed; the one carve-out (see [state statute]) covers nonresident electricians **licensed elsewhere** (in-state application after 10 days).
- **Electrical ([state statute]/227A.030(2)):** an electrician's duties need a licensed/master electrician **present on site**; carve-out = maintenance worker doing **routine maintenance** only. Line: breaker reset, lamp/ballast in kind — stop at panels/circuits.
- **Plumbing (see [state statute]):** master/journeyman license + GL ≥[amount]. Line: close a valve, stop flow, contain/extract — licensed plumber repairs. The "maintenance man" exemption (318.020(2)) is employee-shaped; no reading of your state's law extends it to an outside contractor — **do not build an offering on it.**
- **Sprinkler ([state statute]:** certificate required for install/repair/alteration/extension/**maintenance**/inspection (exception: ≤10 heads on domestic water). Line: never shut/drain/cap/restart.
- **Elevators ([state statute]:** license required. **HVAC ([state statute]:** not fetched verbatim — verify before writing it down or advertising.

## 7. Authorization — capture it or fund the repair

The 2am caller often can't spend (DC DGS: the COTR can't obligate without the Contracting Officer's written consent. UK: no PO = work at risk of nonpayment). Emergency verbal is allowed; verbal-only is not — written follow-up before work proceeds / earliest opportunity (Hyattsville; GSA added scope: proposal with NTE + time, CO approval first).
**Verbatim capture:** "Before I roll a truck I need three things on the record. One: your full name and title, and confirmation that you're authorized to approve emergency work at this property. Two: a PO or work order number if your system needs one — and if you can't issue one at this hour, tell me who does in the morning. Three: a not-to-exceed number. My technician will stop and call you before he passes it. I'm texting you a one-line confirmation of all three right now; reply 'approved' and we're moving." Send it **before** the truck moves.
**Escalation (GSA):** unidentified 4 hrs after arrival → escalate a level; won't finish in-window → notify with a schedule; update ordering official + AHJ every 24 hrs until complete.

## 8. Access

24/7 advertising grants no entry: Hyattsville bars work 7pm–7am Mon–Fri and weekends — **including emergencies** — without written DPW permission. Settle access first. **Badging is a lead time** (no unbadged entry; some buildings need fingerprint checks) — track it on the account card. **Keys are a named liability** (UMaine: replacement + full re-keying if security is compromised).

## 9. Money (PLACEHOLDER/DEMO) + close-out + log

Inputs: `[[P1]]` rate · `[[P3]]` call-out fee · `[[P4]]` minimum hrs · `[[P5]]` travel · `[[P6]]` material markup · `[[P7]]` burdened night cost/hr · `[[P8]]` weekly stipend.
**Billed** = `[[P3]]` + (max(hrs on site, `[[P4]]`) × `[[P1]]`) + travel `[[P5]]` + (materials × (1 + `[[P6]]`)). DEMO worked example (full text): **[amount] DEMO**.
**Buyer pays for less:** UMaine — prices all-inclusive (transport, trip charges, tools; no travel time; rates start on site). DC DGS — materials at cost, no markup; the hourly rate absorbs everything incl. travel and subs. DEMO: the §9 call bills **[amount]**, or **[amount]** with no call-out line on the buyer's form (−23.6%, identical work). **Read the pricing form before quoting; the model must survive a buyer who pays for none of the drive.**
**Minimum-hours trap:** buyers may pick the cheaper branch (UMaine: ≥8 continuous hrs → no mobilization fees; <8 → lesser of 8-hr minimum or hourly + mobilization) — DEMO: buyer pays [amount], not [amount].
**Contribution:** billed − (hrs paid × `[[P7]]`) − (`[[P8]]` ÷ calls/week) − vehicle/fuel. DEMO result: **[amount] DEMO**.
**On site (Alameda):** assess + update on recommended repairs · repair to restore operation · **notify status before departing** — the skipped step that gets remembered.
**Close-out:** status given before leaving · photos (before/during/after, failed part, meter readings) · written scope — done/temporary/remaining · hazard report ≤24 hrs · impairment → fire watch + AHJ notice in writing · verbal approval → written (same night/first thing) · work order updated (DC DGS ≤1 business day) · supplier invoices attached (Hyattsville: missing = delayed/partial payment) · log row done. **Photos are a payment condition** (DC DGS: uploaded evidence; failure = payment denied until fulfilled).
**The log is the sales asset:** 12 months of real medians answers RFP questions (local resources, headcount, named Dispatcher).
**Do not:** quote a response number without naming the clock · dispatch into uncleared gas/CO · work past §6 lines · impair a fire system · roof at night · roll without the §7 capture · leave without the status notification.
