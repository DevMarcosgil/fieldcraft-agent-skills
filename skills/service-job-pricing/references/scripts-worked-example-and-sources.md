# Scripts, Worked Example, and Sources — service-job-pricing detail

Detail for `references/full-source.md`. Open when pricing a live job end to end, making the
not-to-exceed or change-order call, or checking a source. Placeholders are
`[[[Your Company]-INPUT: …]]`; every figure tagged **(ILLUSTRATIVE)** shows arithmetic only —
not [Your Company]'s number, not a [Your Service Area] market rate, never on a customer document.

## 1. Verbatim script — the call when a job is heading for the NTE cap

> "I'm at [building], on the [job]. I'm at [X] hours against the [$NTE] you approved — that's about
> [%] of the cap. What's left is [specific remaining work], and my honest estimate to finish is [Y]
> more hours plus [$Z] in material.
>
> That puts us [over / right at] the cap. I can do one of three things: stop right now and leave it
> [safe / secure] as is, keep going to exactly the cap and stop there, or you raise the cap to
> [$new number] and I finish today. Which do you want?
>
> Whichever you pick, I need it in an email or a text before I touch anything else, and I'll send
> you the hours and receipts for what's done so far."

Then send it in writing the same day. A verbal raise of a cap is not a raise of a cap.

## 2. Verbatim script — change order at the point of discovery

> "Before I go any further: what I found isn't in the scope you approved. [Describe it in one
> sentence.] Here's a photo.
>
> To do it right adds [X] hours and [$Y] in material — [$total] added to the job, and [N] extra
> days.
>
> I'm stopping on that part until you send me a written change order or an email approving that
> number. Everything else in the original scope keeps moving. Do you want it priced as a firm
> number, or hourly with a cap?"

## 3. Worked example, end to end (every figure ILLUSTRATIVE)

Small job — the kind `fm-buyer-intel` Q15 is designed to win: patch and repaint a damaged
partition wall section in an occupied office. Six figures
fill slots that are blanks on purpose — wage, PTO/holiday, utilization, overhead pool, target
margin and trip charge — tagged line by line so none can be lifted onto a quote by mistake.

```
COST OF AN HOUR (one labor category)
  Base wage                                          [amount]/hr   ILLUSTRATIVE [[[Your Company]-INPUT]]
  Annual wage cost              [amount] x 2,080     = [amount]     ILLUSTRATIVE
  Employer burden (FICA/FUTA/SUTA/WC/GL+auto)      = [amount]     ILLUSTRATIVE [[[Your Company]-INPUT]]
  Annual worked hours           2,080 - 80 - 48    =  1,952      ILLUSTRATIVE [[[Your Company]-INPUT]]
  Cost per WORKED hour          [amount] / 1,952    = [amount]      ILLUSTRATIVE
  Billable hours at 70% util.   1,952 x 0.70       =  1,366      ILLUSTRATIVE [[[Your Company]-INPUT]]
  Cost per BILLABLE hour        [amount] / 1,366    = [amount]      ILLUSTRATIVE
  Overhead per billable hour    [amount] / 4,099    = [amount]      ILLUSTRATIVE [[[Your Company]-INPUT]]
  FULLY BURDENED COST                              = [amount]/hr   ILLUSTRATIVE

PRICE
  Target margin 20%             [amount] / 0.80      = [amount]/hr   ILLUSTRATIVE [[[Your Company]-INPUT]]

THE JOB
  On-site labor                 3.0 hrs x [amount]   =   [amount]   ILLUSTRATIVE
  Trip charge (buyer allows one), flat             =    [amount]   ILLUSTRATIVE [[[Your Company]-INPUT]]
                                                                 NOT a [Your Company] trip charge.
                                                                 [Your Company] has not set one.
  Materials  [amount] + 6% [Your Service Area] tax = [amount] cost
             x 1.10 (the Bucks County PA bid cap,
                     used here only to show the
                     arithmetic — not [Your Company]'s markup) = [amount]  ILLUSTRATIVE [[[Your Company]-INPUT]]
  ---------------------------------------------------------------
  QUOTED TOTAL                                       [amount]   ILLUSTRATIVE — not a [Your Company] price

  Sales tax collected from customer: [amount] - installed into real property, [Your Company] is the consumer
  Bucket: construction (repair/alteration of real property) -> 30 business day terms
  Model: lump sum (scope fully visible on the walk-through)
```

Two checks before this goes out:

- **The travel hour is already paid payroll** under 29 CFR 785.38. It sits inside the 70%
  utilization figure, which is why the trip charge is recovery and not a second bite. If the
  buyer's document **forbids** a trip charge, delete that [amount] line — and confirm the utilization
  number genuinely reflects that unreimbursed drive, or the hourly rate is too low.
- **Minimum increment:** 3.0 hours clears any minimum. On a 40-minute job the rate card's minimum
  and rounding convention decide the number, not the stopwatch.

## 4. Transplant warnings — published numbers that are structure only

- **WSDOT 2.5× wage-to-bill multiple:** Engineer 1 at Direct Labor [amount] + ICR 120% ([amount]) + Fixed
  Fee 30% ([amount]) = Billing Rate [amount]. A Washington State A&E consultant methodology; it shows
  the shape of a build-up, not [Your Company]'s multiple and not [Your Service Area] evidence.
- **UIC charge-out card:** Carpenters [amount]/hr, Electricians [amount], Plumbers [amount], Painters
  [amount], Building Service Workers [amount], Maintenance Labor [amount]. A Chicago union
  public-university internal charge-out with no effective date, no overtime multiplier and no
  minimum charge on the page — structure of a trade-by-trade card only, never a market benchmark.
- **10% material markup:** Bucks County PA's HVAC bid cap (three of four bidders bid
  exactly 10%). Published caps run 0% to 15%; there is no industry standard in evidence.

## 5. Sources

**Federal tax and wage law**
- IRS Publication 15 (2026), Employer's Tax Guide — https://www.irs.gov/publications/p15
- IRS Topic No. 751, Social Security and Medicare withholding rates — https://www.irs.gov/taxtopics/tc751
- 29 CFR part 785 (travel time: 785.34, 785.35, 785.36, 785.38) — https://www.ecfr.gov/current/title-29/subtitle-B/chapter-V/subchapter-B/part-785
- U.S. Department of Labor, Overtime Pay — https://www.dol.gov/agencies/whd/overtime

**[Your Service Area] statutes and regulations**
- [state statute], contribution rates and the 2.7% entry rate — [example-state source]
- [state statute], new contract-construction employers at the maximum rate — [example-state source]
- [state statute], seventh-day premium — [example-state source]
- [state statute], overtime — [example-state source]
- [state statute], definitions including "construction" — [example-state source]
- [state statute], prompt payment, 12% interest, certified-mail step — [example-state source]
- [state statute], retainage — [example-state source]
- [state statute], costs and attorney's fees — [example-state source]
- [state statute], scope of the act — [example-state source]
- [state statute], enumerated taxable services — version effective 8/1/2026 (2026 state legislation, sec. 12); landscaping and janitorial were added by earlier amendments, not by this one — [example-state source]
- [state regulation], contractors as consumers of building materials — [example-state source]

**[Your Service Area] agencies**
- [Your Service Area] Office of Unemployment Insurance — [example-state source]
- [Your Service Area] OUI, taxable wage base — [example-state source]
- [Your Service Area] OUI, tax rate schedules — [example-state source]
- [Your Service Area] DOR, taxable services sold to builders and contractors — [example-state source]
- [Your Service Area] DOR, janitorial services FAQ — [example-state source]
- Commonwealth of [Your Service Area], General Conditions of the Contract for Construction, rev. March 1, 2019 — [example-state source]

**Workers compensation**
- NCCI, [Your Service Area] State Advisory Forum 2025 (loss costs, the −9.7% proposal) — https://www.ncci.com/Articles/Documents/II_StateAdvisoryForumState_KY_2025.pdf
- NCCI Scopes, Code 5403 Carpentry—NOC — https://www.ncci.com/manual_revisions/Scopes/scopes/5403/2013-07-01/revision.htm
- NCCI Scopes, Code 5645 Carpentry—Detached One or Two Family Dwellings — https://www.ncci.com/manual_revisions/Scopes/scopes/5645/2011-02-01/revision.htm
- Oregon DFR Final Order, Bighorn Construction Solutions LLC, INS-WCA 18-06-008 (Oregon rule; corroboration of the principle only) — https://dfr.oregon.gov/AdminOrders/actions_2019/18-JOB-EXAMPLE-construction-20190913.pdf

**Cost, rate and contract structure**
- BLS, Employer Costs for Employee Compensation, June 2026 — https://www.bls.gov/news.release/ecec.nr0.htm
- BLS ECEC Table 4, construction row — fetched and confirmed 2026-09-09 against "Table 4.
  Employer Costs for Employee Compensation for private industry workers by occupational and
  industry group [June 2026]" — https://www.bls.gov/news.release/ecec.t04.htm
- WSDOT, Direct Labor and Billing Information — https://wsdot.wa.gov/sites/default/files/2023-04/Direct-Labor-Billing-Information.pdf
- FAR 16.601, Time-and-materials contracts — https://www.acquisition.gov/far/16.601
- FAR 31.203, Indirect costs — https://www.acquisition.gov/far/31.203
- FAR 52.232-7, Payments under Time-and-Materials and Labor-Hour Contracts — https://www.acquisition.gov/far/52.232-7
- FAR 52.232-25, Prompt Payment (proper invoice definition) — https://www.acquisition.gov/far/52.232-25
- FAR 52.243-1, Changes—Fixed-Price — https://www.acquisition.gov/far/52.243-1
- HUDAR 2452.237-81, Labor categories, unit prices per hour, and payment — https://www.acquisition.gov/hudar/2452.237-81-labor-categories-unit-prices-hour-and-payment.
- GSA, sample terms for hardware maintenance SIN 811212 (radius, quarter-hour proration) — https://www.gsa.gov/buy-through-us/purchasing-programs/multiple-award-schedule/sample-terms-for-hardware-maintenance-sin-811212
- DC Department of General Services, On-Call Facility Maintenance and Repair Services, DCAM-20-NC-RFP-0013 — https://dgs.dc.gov/sites/default/files/dc/sites/dgs/publication/attachments/DCAM-20-NC-RFP-0013%20-%20On-Call%20Facility%20Maintenance%20and%20Repair%20Services_1.pdf
- Village of Hastings-on-Hudson NY, Hourly Rate Trade Labor Services: Plumbing & HVAC — https://hohny.gov/DocumentCenter/View/5158/Trade-Labor-Bid-Plumbing-and-HVAC
- Bucks County PA, HVAC Maintenance bid tabulation (10% material markup cap) — https://www.buckscounty.gov/DocumentCenter/View/16054/54-0923-HVAC-Maintenance-Official
- University of Illinois Chicago Facilities Management service rates (structure only, not a benchmark) — https://fm.uic.edu/service-rates/
