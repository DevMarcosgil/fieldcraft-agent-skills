# Buyer Pricing Conventions — what published commercial and institutional buyers actually require

Support material for `service-job-pricing` sections 10 through 14. Everything here is quoted from a
document that was actually fetched and read. **These are structural conventions, not price levels.**
None of them is [Your Service Area] market evidence, and no rate below is [Your Company]'s rate.

Documents drawn on:

| Short name | Document |
|---|---|
| **DC DGS** | DC Department of General Services, On-Call Facility Maintenance and Repair Services, DCAM-20-NC-RFP-0013 |
| **Hastings** | Village of Hastings-on-Hudson NY, Hourly Rate Trade Labor Services: Plumbing & HVAC |
| **GSA** | GSA sample terms for hardware maintenance, SIN 811212 |
| **Bucks County** | Bucks County PA, HVAC Maintenance bid tabulation |
| **[Your Service Area] GC** | Commonwealth of [Your Service Area], General Conditions of the Contract for Construction, rev. 3/1/2019 |
| **UIC** | University of Illinois Chicago Facilities Management published service rates |
| **HUDAR / FAR** | Federal acquisition regulation text |

---

## 1. The loaded rate has to cover everything — three buyers say it three ways

**DC DGS**, verbatim — the hourly rates and at-cost materials

> "shall be the Contractor's sole method of compensation and as such, shall be sufficient to cover
> all of the services including, but not limited to, all labor, supplies, repairs, tools, vehicles,
> transportation, travel to and from work sites, per diem, subcontractor cost, overhead and profit
> tied to the Contractor's labor hourly rates (exclusive of any overhead and profit tied to the
> Contractor's materials and supplies, which shall be prohibited as noted in Section
> B.2.1.a).(ii) above)..."

That parenthetical is not filler — it is the same buyer's 0% material-markup rule (section 6 below)
stated a second time inside the compensation clause. Quote the sentence without it and the document
looks more generous than it is.

**Hastings**, verbatim:

> "The cost per hour includes all necessary tools, vehicles, equipment, payroll, taxes fringe
> benefits, other overhead and profit"

and

> "the Contractor will be reimbursed for only authorized hours worked on the site at the bid cost
> per hour."

On-site hours only. The travel is the contractor's.

**HUDAR 2452.237-81**, the whole idea in one sentence:

> "The unit price per hour is inclusive of the hourly wage plus any applicable labor overhead,
> General and Administrative (G&A) expenses, and profit."

**What [Your Company] does with this.** Before quoting an hourly number to any commercial buyer, find the
sentence in their document that says what the rate must cover. If it says travel is inside the rate,
[Your Company]'s utilization figure has to already reflect that unpaid drive — otherwise the rate is too low by
exactly the amount of the drive.

---

## 2. Rate cards are built by labor category, never as one blended number

**Hastings** asks for separate hourly rates for **Foreman, Journeyman, Helper, and Laborer-General**
in each trade, plus a single **Materials Markup %** line, plus estimated hours per category.

A public institution's published internal charge-out card shows the same shape at a different scale
— **UIC**: Carpenters [amount]/hr, Electricians [amount], Plumbers [amount], Painters [amount], Building
Service Workers [amount], Maintenance Labor [amount].

**Read UIC for structure only.** It is a Chicago union public-university internal rate. The page
carried **no effective date, no overtime multiplier and no minimum charge**. It is not a [Your Service Area]
market benchmark and must never be quoted as one.

---

## 3. Travel: refused as a line, or bounded by a radius

Both DC DGS and Hastings (section 1) push travel inside the loaded rate. The alternative published
structure is a radius.

**GSA**, verbatim:

> "The maintenance and/or repair service rates per the contract are applicable to any ordering
> activity locations within a [insert number of miles] mile radius of the Contractor/Original
> Equipment Manufacturer, also known as OEM, service points."

Travel beyond the radius is negotiated at the order level.

**Decision table for [Your Company]**

| What the buyer's document says | What [Your Company] does |
|---|---|
| Travel is inside the rate | No trip line. Confirm utilization already carries the drive |
| A trip charge is allowed | Quote it as its own line |
| Nothing at all | Propose a radius: rates apply within `[[[Your Company]-INPUT: miles from [Your Service Area] / from [Your Service Area]]]`, beyond that quoted per call |

Remember the statutory backdrop from `references/example-state-money-rules.md` §3.3: shop-to-site,
site-to-site and emergency call-out travel are **paid payroll** regardless of what the customer
agrees to reimburse.

---

## 4. Minimum increments and the definition of "normal hours"

**GSA**, verbatim:

> "Periods of less than one hour will be prorated to the nearest quarter hour."

and, defining the regular window:

> "a mutually agreed upon nine (9) hour principal period of maintenance, Monday through Friday,
> exclusive of holidays observed at the ordering activity location."

**DC DGS**, verbatim:

> "Normal Working Hours - is the time period of: 6:00am - 8:00pm."

**This is the trap.** A commercial buyer's "normal hours" can be a 14-hour window. If [Your Company]'s rate card
assumes 8–5 is normal and the signed MSA says 6 a.m.–8 p.m., every evening premium has been given
away in writing. **Read the buyer's hours definition before pricing the after-hours multiplier.**

**No verifiable source for minimum call-out charges was located.** The 1-hour / 2-hour / 4-hour
minimums that circulate in the trade surfaced only in search summaries of university pages that
could not be fetched. The GSA quarter-hour proration above is the only minimum-increment language
actually read. Set [Your Company]'s minimum from [Your Company]'s own cost of rolling a truck and state it on the rate
card — do not attribute it to an industry standard.

---

## 5. Response-time tiers, as a real contract writes them

**DC DGS** defines the term first, verbatim:

> "Response Time means the time period in which the Contractor, after initial notification by the
> District, is required to be physically on the premises at the work site, with appropriate tools,
> equipment, and materials, ready to perform the required Work."

Then the tiers:

- Routine — *"The Contractor must respond within three (3) hours by telephone and seventy-two
  (72)-hours, on site"*
- Emergency — *"Services that require response within two (2)-hours... primarily include response
  to emergency situations that present an immediate health or safety risk and/or impairs building
  or programmatic operations."*

Note that "response" means **on site with tools**, not a returned phone call. Any response time [Your Company]
publishes or signs has to be honest against a drive from [Your Service Area] plus loading the
truck. Operational handling of the call itself belongs to `after-hours-dispatch`; the point here is
only that a promised response time is a cost input, because it constrains rotation, staging and
overtime.

---

## 6. Materials: the cap lives in the buyer's document

| Buyer | Rule, verbatim where quoted |
|---|---|
| **DC DGS** | **0% markup** — *"All Material and Supplies shall be furnished to the District at Contractor cost; the District will not accept any mark-up on the purchase of such materials and supplies."* |
| **FAR 52.232-7** | **0% profit** — *"the Government will not pay profit or fee to the prime Contractor on materials"* |
| **Bucks County** | **10% cap** — bid line item *"Mark up on materials, Not to exceed 10%"*. Three of the four bidders bid exactly 10% |
| **Hastings** | Contractor-quoted percentage, on a "Materials Markup %" line |
| **[Your Service Area] GC** | **15%** for overhead **and** profit combined, once only (§14.1.3) |

**The honest statement, and the only one supportable:** published caps range from 0% to 15%; the
buyer's own document usually sets the cap; [Your Company]'s job is to read it before quoting. **There is no
industry-standard material markup in evidence.** FAR's no-profit-on-materials rule is federal and
does not govern a [Your Service Area] property manager.

**Handling survives even where profit does not.** FAR 16.601(a) defines "Materials" to include
*"(4) Applicable indirect costs"* alongside direct materials and other direct costs. **Hastings**
splits it explicitly:

> "The mark-up is to include all overhead, profit and handling off site. Unloading and handling at
> the site will be paid for under the as bid hourly rate."

**Caution:** FAR 16.601(a) defines "Direct materials," "Hourly rate" and "Materials" — it does
**not** define *"material handling costs."* FAR 16.601(c)(3) does address material handling costs,
but its verbatim text was not fetched and is not reproduced here. **Do not quote a definition of that
term from either paragraph.**

---

## 7. T&M and the not-to-exceed cap

**FAR 16.601(b)** defines T&M as acquisition of supplies or services on the basis of

> "(1) Direct labor hours at specified fixed hourly rates that include wages, overhead, general and
> administrative expenses, and profit; and (2) Actual cost for materials (except as provided for in
> 31.205-26(e) and (f))."

**When T&M-with-NTE is the right instrument**, per a [Your Service Area] public owner — [Your Service Area] GC §14.1.2(3):

> "on a time and materials basis with a not to exceed price limitation, when the scope of the Work
> is not readily determined prior to the execution of the Work... Additionally, the Contractor must
> provide detailed labor and materials documentation of the Work once performed for the
> reconciliation of the time and materials basis cost of the work."

**Who picks the model — usually not [Your Company].** DC DGS §C.5.2, verbatim:

> "The Contractor shall prepare an estimate of the costs necessary to address a Service Request(s)...
> in the format of either Time and Material or Lump Sum. The decision as to which of these two (2)
> pricing methods shall be used for any particular assignment shall be made by the Department in its
> sole and absolute discretion."

**The cap is one-sided. Read the second half.**

FAR 16.601(d)(2):

> "The contract or order includes a ceiling price that the contractor exceeds at its own risk."

FAR 52.232-7(e):

> "The Government will not be obligated to pay the Contractor any amount in excess of the ceiling
> price in the Schedule, and the Contractor shall not be obligated to continue performance if to do
> so would exceed the ceiling price..."

The contractor's only protection is the right to **stop** at the cap. There is no right to be paid
past it. A mid-job material price increase inside a capped T&M job comes straight out of [Your Company]'s
margin, which is why `service-job-pricing` §12.2 requires a stop-and-notify trigger at a stated
percentage of the cap rather than a hope that the customer will be reasonable at reconciliation.

**Even emergency work gets a quoted number.** Hastings, verbatim:

> "Vendor must submit a quote on the Quote Sheet identifying the total not-to-exceed price and a
> breakdown of labor and materials. The form must be returned to the Village on the same or next
> business day."

and for non-emergency work:

> "No work shall proceed, nor shall materials be ordered, until such time as a countersigned Quote
> Sheet"

is issued. An open meter is not how commercial on-call work is bought.

---

## 8. Overhead allocation, the federal cost principle

**FAR 31.203**, verbatim:

> "The contractor shall accumulate indirect costs by logical cost groupings... The base selected
> shall allocate the grouping on the basis of the benefits accruing to intermediate and final cost
> objectives"

and

> "Once an appropriate base for allocating indirect costs has been accepted, the contractor shall
> not fragment the base by removing individual elements."

The second sentence is the discipline: pick one base (billable field hours for [Your Company]), then do not
carve favourable jobs out of it to make a bid look better.

---

## 9. What an accounts-payable department needs before it pays

**FAR 52.232-25(a)(3)** — the most complete published definition of a proper invoice:

(i) name and address of the Contractor; (ii) invoice date and invoice number; (iii) contract number
or other authorization, including order number and line item number; (iv) description, quantity,
unit of measure, unit price, and extended price of supplies delivered or services performed;
(v) shipping and payment terms; (vi) name and address of the Contractor official to whom payment is
to be sent; (vii) name, title, phone number and mailing address of the person to notify of a
defective invoice; (viii) Taxpayer Identification Number; (ix) EFT banking information; (x) any
other information or documentation required by the contract.

**DC DGS §§G.2.2, G.2.3** — the commercial-style version, requiring on the invoice: contractor's
name, federal tax ID and invoice date; contract number and invoice number; the buyer's **Purchase
Order number**; description, price, quantity and the **date(s) services were performed**; and
supporting documentation.

And the teeth, verbatim:

> "The District shall not be required to pay invoiced amounts or corresponding interest payments for
> invoices that are not properly prepared as required under this Contract."

Plus a specific one worth copying into [Your Company]'s close-out checklist (DC DGS §C.5.10):

> "Invoices will not be processed if equipment warranty information is not provided."

**Tie-back:** [Your Service Area]'s 12% prompt-pay interest only begins on a *"timely, properly completed,
undisputed request for payment"* ([state statute] A defective invoice does not start the clock, so
invoice quality is a cash-flow control, not paperwork.

---

## 10. Three transplant warnings, restated

1. **WSDOT's 2.5× wage-to-bill multiple** — a Washington State A&E consultant methodology.
2. **UIC's [amount] carpenter rate** — a Chicago union public-university internal charge-out.
3. **Bucks County's 10% material markup** — one Pennsylvania county's bid cap.

They show **structure**. They are not [Your Service Area] market evidence and must never be reproduced as
[Your Company]'s numbers. No [Your Service Area] commercial maintenance labor comparable was located in any of this
research; the published rate cards recovered are Chicago, Washington DC, suburban New York and
Pennsylvania.

---

## Sources

- DC Department of General Services, DCAM-20-NC-RFP-0013, On-Call Facility Maintenance and Repair Services — https://dgs.dc.gov/sites/default/files/dc/sites/dgs/publication/attachments/DCAM-20-NC-RFP-0013%20-%20On-Call%20Facility%20Maintenance%20and%20Repair%20Services_1.pdf
- Village of Hastings-on-Hudson NY, Hourly Rate Trade Labor Services: Plumbing & HVAC — https://hohny.gov/DocumentCenter/View/5158/Trade-Labor-Bid-Plumbing-and-HVAC
- GSA, sample terms for hardware maintenance SIN 811212 — https://www.gsa.gov/buy-through-us/purchasing-programs/multiple-award-schedule/sample-terms-for-hardware-maintenance-sin-811212
- Bucks County PA, HVAC Maintenance bid tabulation — https://www.buckscounty.gov/DocumentCenter/View/16054/54-0923-HVAC-Maintenance-Official
- Commonwealth of [Your Service Area], General Conditions of the Contract for Construction (rev. 3/1/2019) — [example-state source]
- University of Illinois Chicago Facilities Management service rates — https://fm.uic.edu/service-rates/
- FAR 16.601 — https://www.acquisition.gov/far/16.601
- FAR 31.203 — https://www.acquisition.gov/far/31.203
- FAR 52.232-7 — https://www.acquisition.gov/far/52.232-7
- FAR 52.232-25 — https://www.acquisition.gov/far/52.232-25
- HUDAR 2452.237-81 — https://www.acquisition.gov/hudar/2452.237-81-labor-categories-unit-prices-hour-and-payment.
- WSDOT, Direct Labor and Billing Information — https://wsdot.wa.gov/sites/default/files/2023-04/Direct-Labor-Billing-Information.pdf
- [state statute] — [example-state source]
