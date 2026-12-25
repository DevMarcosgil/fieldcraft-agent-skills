# Compliance — why the engine is shaped the way it is

Distilled from Part 3 of the source SOP (`<your-workspace-path>`), which is our synthesis of TCPA, carrier A2P rules, Google's fake-engagement policy, and the FTC's consumer-review rule. **This is an operating summary, not legal advice.** The model this offer is based on never mentions any of it on air — it is the part that can actually bite, and it is designed into the workflow, not bolted on.

## TCPA — texting past customers

- Automated marketing texts to US cell phones require **prior express written consent** from each recipient. A past-customer list proves a business relationship; it is **not** by itself consent to receive marketing texts from a new platform or number.
- Design rules for every campaign:
  1. **Consent basis documented per brand/client before the list loads**: how the numbers were collected, and that customers agreed to be texted by the business. For an outside client, the client signs off on the basis in the service agreement — it is *their* customer data, used only for *their* campaign.
  2. **The business is identified** in the message (the owner's-voice copy does this naturally — keep it; never impersonate a customer or a third party).
  3. **Opt-out in message 1** ("Reply STOP to end/opt out"), honored **immediately and permanently**, across all future campaigns for that brand. If sending through HighLevel, verify platform STOP handling is on before the first send.
  4. **Quiet hours:** 8 AM–9 PM in the recipient's local time.
  5. **The exposure is why the drip exists:** statutory TCPA damages run [amount]–[amount] *per text*. A 1,000-name blast done wrong is a seven-figure theoretical liability. Small consented batches are the risk control, not a style choice.
- Cold texts to *prospects* (businesses we want as clients) carry the same rules; the owner's standing practice already covers them: published business numbers only, exact copy approved first, small paced batches, STOP line.

## A2P 10DLC — the carrier layer (HighLevel sends)

- Application-to-person texts from a local number through a platform require **A2P 10DLC brand + campaign registration**. Unregistered traffic gets filtered or blocked by carriers, and platforms fine unregistered sending.
- The model's onboarding already reflects this — the client's **EIN + legal business name are collected at signup** "because we're going to A2P approver." Copy that: registration is a per-client onboarding task, filed **before** the first platform send, never after.
- Client zero's Dec 9 sends avoided this layer entirely by going from the owner's phone on his own number — one reason the Pixel is the default channel for his own businesses (see `highlevel.md` for the location's SMS state).

## Google + FTC — the review rules

- **Review gating is prohibited.** Google's fake-engagement policy bans selectively soliciting positive reviews and discouraging negative ones. Non-negotiable design consequence: **the ask goes to every eligible past customer, identically.** No "Were you happy? 👍/👎" step that routes happy customers to Google and unhappy ones to a private form. If a feedback question is ever added, the Google review link must be offered identically regardless of the answer.
- **No incentivized reviews.** No discounts, gifts, or entries in exchange for a review. (Free NFC review cards/plates are compliant: they merely carry the link and work for any customer who chooses to tap — nothing of value flows to the reviewer.)
- **No fake reviews, ever** — no staff, family, VA, or purchased reviews; no reviewing your own business; no posting on a customer's behalf.
- **Asking is allowed.** Google explicitly permits businesses to ask customers for reviews. The whole model is legal *because* it is a plain ask to real past customers. The drip pace also keeps clear of bulk-abuse signals and review-velocity weirdness.
- **Respond honestly** — no arguing, no astroturfed rebuttals (the reply discipline itself lives in `local-website-growth`).
- The FTC's 2024 consumer-review rule points the same direction: no fake reviews, no review suppression. Ask everyone, publish everything, respond like a pro.

## The one-table version

| The tempting shortcut | The engine's rule |
|---|---|
| Load the list, blast it | Consent basis documented, then small paced batches — his tap per batch |
| Ask only the happy customers | Everyone eligible gets the identical ask |
| "Tap for a freebie, leave a review" | Nothing of value for a review, ever |
| Text from any number that works | Pixel for his businesses; registered A2P for platform sends |
| Follow up until they answer | One follow-up, to non-repliers only, then never again |
