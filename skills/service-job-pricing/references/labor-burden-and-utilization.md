# Labor Burden, Classification and Utilization — reference

Support material for `service-job-pricing` sections 4 through 8. Every [Your Company]-specific figure is a blank
here too. Placeholders are `[[[Your Company]-INPUT: ...]]`; illustrative arithmetic is tagged
**(ILLUSTRATIVE)**.

---

## 1. The burden line items, one at a time

### 1.1 Employer FICA — sourced

IRS Publication 15 (2026), verbatim:

> "The rate of social security tax on taxable wages is 6.2% each for the employer and employee. The
> social security wage base limit is [amount]."

> "The Medicare tax rate is 1.45% each for the employee and employer, unchanged from 2025."

Combined employer side: **7.65%** of wages, with the 6.2% half stopping at [amount] and the 1.45%
half never stopping.

**The 0.9% Additional Medicare Tax is not burden.** IRS Topic 751, verbatim:

> "Employers are responsible for withholding the 0.9% Additional Medicare tax on an individual's
> wages paid in excess of [amount] in a calendar year, without regard to filing status."

and, in the same topic, plainly:

> "There's no employer match for Additional Medicare tax."

Withholding is the employee's money moving through [Your Company]'s payroll. The employer does not match it,
so it never enters a labor burden calculation. Putting it in overstates cost and therefore price.

### 1.2 FUTA — **unverified, handle with care**

The commonly stated shape is 6.0% on the first [amount] of each employee's wages, with a credit of up
to 5.4% for state unemployment tax paid, leaving a net 0.6% — about [amount] per employee per year at
full credit.

**Grade: INFERENCE.** This came from a search-result summary of IRS Pub 15 / Pub 926 (2026), not
from a fetched page. Before it appears on a live worksheet, open
https://www.irs.gov/publications/p15 and read the FUTA section directly. The dollar stake is small;
the honesty stake is not.

### 1.3 [Your Service Area] SUTA — sourced base, looked-up rate

From [Your Service Area] OUI, verbatim:

> "2026 Taxable Wage Base increased to [amount] per worker."

> "2026 Contribution Rates were set from Rate Schedule A."

> "SCUF is not in effect for 2026."

(SCUF, the Service Capacity Upgrade Fund assessment, returns 1/1/2027 per SB 129.)

Under Rate Schedule A — confirmed both on [Your Service Area] OUI's rate schedule page and in Table A of [state statute] — the **minimum contribution rate is 0.30%** (reserve ratio 8.0% and over) and the
**maximum is 9.00%** (reserve ratio less than −8.0%).

⚠ **Column trap.** In both sources the first numeric column of Table A is the *Trust Fund Adequacy
Rates* schedule, and that column's top row is 0.000%. **Schedule A is the next column over.** An
earlier draft of this file read 0.000% as Schedule A's floor; it is not. Verified 2026-09-09 against
[Your Service Area] OUI's Tax Rate Schedules page (page stamp: "Updated August 3, 2026") and against Table A in
[state statute]

`[[[Your Company]-INPUT: the LLC's 2026 [Your Service Area] OUI contribution rate, from its rate notice]]`

**Annual dollars per employee, at the 2026 [amount] base:**

| Rate | Annual UI per employee |
|---|---|
| 0.30% (Schedule A minimum) | [amount] |
| 2.7% (entry rate) | [amount] |
| 9.00% (schedule maximum) | [amount] |

### 1.4 The construction-trades maximum-rate statute

[state statute], verbatim — the subsection opens "Notwithstanding any section of this chapter to the
contrary, on or after July 15, 1984,", omitted here only for length:

> "...any new domestic corporation, or any foreign corporation authorized to do business in this state,
> or any foreign corporation active in conjunction with a domestic corporation in a joint venture,
> partnership or other legal entity engaged in the contract construction trades shall pay
> contributions equal to the maximum rate of contributions payable under the rate schedule in effect
> for any given calendar year as determined by [state statute]; and, such maximum rate of contributions
> shall remain in effect until the employer has employed persons in this state for not less than
> twelve (12) consecutive calendar quarters ending as of June 30 immediately preceding the
> computation date. Thereafter, such employer's contribution rate shall be determined in accordance
> with the provisions of [state statute]"

Subsection (2) extends the same treatment to new proprietorships and partnerships in the contract
construction trades.

**And [state statute]–(2)** sets the floor for everyone else:

> "Except as otherwise provided in this section, no subject employer's contribution rate shall be
> less than two and seven-tenths percent (2.7%),
> unless he or she has been an employer subject to the provisions of this chapter for twelve (12)
> consecutive calendar quarters ended as of the computation date."

**INFERENCE (arithmetic, verifiable, not published):** the spread between [amount]–[amount] and [amount] per
employee per year is roughly a 3–5% swing on an illustrative [amount]/hr wage — a cost difference with
no relationship to the wage itself, and invisible unless someone looks it up.

**Two unresolved questions, both of them phone calls, not judgements:**

1. **Does [state statute] reach an LLC? The text cuts both ways.** *Against:* subsection (1) names
   corporations, subsection (2) names proprietorships and partnerships, and elsewhere in [Your Service Area]
   law [state statute] lists "limited liability company" as an entity type distinct from corporation
   and partnership. *For:* subsection (1)'s own words reach a "joint venture, partnership **or other
   legal entity** engaged in the contract construction trades," and [state statute] itself closes with
   "or any other legal entity" — this chapter does sweep up unnamed forms. **Budget the maximum rate
   until [Your Service Area] OUI answers in writing.** Do not read the absence of the word "LLC" as an answer.
2. **[Your Company] is a DBA under an existing LLC.** If that LLC already has a UI account and rate history,
   [Your Company] may inherit an established experience rate — or the new activity may trigger a
   reclassification. Either way the rate is a lookup on the LLC's own rate notice.

### 1.5 Workers compensation

[Your Company]'s rate is not a public number. The chain is:

```
filed loss cost (NCCI, approved by [Your Service Area] DOI)
  x carrier's loss cost multiplier
  x [Your Company]'s experience modification factor
  = [Your Company]'s rate per [amount] of payroll, per class code
```

NCCI's own description of its role, verbatim:

> "NCCI is a licensed advisory organization authorized to make recommended loss cost filings on
> behalf of workers compensation insurance companies in [Your Service Area]"

> "'Loss cost' refers to the portion of workers compensation rates that are filed by the advisory
> organization and are allocated to pay losses but not carrier expenses... Carriers can use the
> approved loss costs as the basis for their rates, typically adjusting them for expenses with a
> loss cost multiplier."

**The 2026 filing.** NCCI **proposed** a decrease, verbatim:

> "The filing proposes a -9.7% decrease to the current loss costs for the voluntary market,
> effective January 1, 2026."

Filed September 3, 2025 with the [Your Service Area] Department of Insurance. **No approval order was located.
Treat −9.7% as a proposal only.** Do not price a job, or a renewal, on the assumption it took
effect.

`[[[Your Company]-INPUT: rate per [amount] of payroll, per class code, from the declarations page]]`
`[[[Your Company]-INPUT: experience modification factor]]`

### 1.6 General liability and commercial auto

**Unknown, and no primary source found.** How GL is rated for a maintenance / light-construction
contractor in [Your Service Area] — per [amount] of payroll versus per [amount] of receipts, and at what class —
could not be established from a primary source. It comes off [Your Company]'s GL declarations page.

Method regardless of basis:

```
Annual GL + auto premium ÷ the same base used for allocation (payroll $, receipts $, or billable hrs)
= the per-hour allocation that goes in the burden table
```

`[[[Your Company]-INPUT: annual GL premium]]` · `[[[Your Company]-INPUT: annual commercial auto premium]]` ·
`[[[Your Company]-INPUT: the rating basis stated on the policy]]`

---

## 2. Worked burden build-up (ILLUSTRATIVE — none of these are [Your Company]'s numbers)

```
A  Base wage                                              [amount] /hr
B  Paid hours per year                                     2,080
C  Annual wage cost               A x B                  [amount]

   Social Security 6.2%           0.062 x 52,000        =  [amount]
   Medicare 1.45%                 0.0145 x 52,000       =    [amount]
   FUTA net 0.6% on first [amount]  (UNVERIFIED)          =     [amount]
   [Your Service Area] SUTA 2.7% on first [amount]                        =    [amount]
   Workers comp [amount] per [amount]    0.08 x 52,000         =  [amount]
   GL + auto allocation                                 =  [amount]
   Employer health / retirement                         =      [amount]
D  BURDEN TOTAL                                         = [amount]

E  Paid non-worked hours   80 PTO + 48 holiday          =    128
F  Worked hours            B - E                        =  1,952
G  Cost per WORKED hour    (C + D) / F                  = [amount]     (1.28x wage)

H  Utilization (MEASURED, not assumed)                  =    70%
I  Billable hours          F x H                        =  1,366
J  Cost per BILLABLE hour  (C + D) / I                  = [amount]     (1.82x wage)

K  Overhead pool / total billable hrs   [amount] / 4,099 = [amount]
L  FULLY BURDENED COST     J + K                        = [amount] /hr
```

Same table at 60% utilization: I = 1,171, J = [amount], K = [amount] / 3,514 = [amount], L = **[amount]**.
**Nothing changed but the utilization**, and the fully burdened cost moved 16.7% — both halves scale
by 1 ÷ utilization, so the whole number moves together. Note that K must be recomputed too: fewer
billable hours means the same overhead pool is spread thinner.

---

## 3. The BLS sanity anchors — and the warning attached to them

Use these only to check whether a burden build-up is roughly sane. They are national, they are not
[Your Service Area], and they are not a rate.

BLS Employer Costs for Employee Compensation, June 2026, private industry, verbatim:

> "Total employer compensation costs for private industry workers averaged [amount] per hour worked in
> June 2026."

Split: wages and salaries [amount] (70.0%); benefit costs [amount] (30.0%). So total cost is roughly
**1.43× wages** nationally, before any company-specific loading.

BLS ECEC Table 4, June 2026, **construction industry** row:

| Component | $/hr worked | % of total |
|---|---|---|
| Total compensation | [amount] | 100.0% |
| Wages and salaries | [amount] | 69.5% |
| Total benefits | [amount] | 30.5% |
| Legally required benefits (FICA + UI + workers comp) | [amount] | 8.5% |

Legally required benefits alone are 8.5% of total compensation — about **12.2% on top of wages**.

**Verification status:** the construction row was re-fetched directly on 2026-09-09 from
https://www.bls.gov/news.release/ecec.t04.htm — "Table 4. Employer Costs for Employee Compensation
for private industry workers by occupational and industry group [June 2026]" — and [amount] / [amount] /
[amount] / [amount] were confirmed. The June 2026 ECEC news release itself was published 2026-09-09.
(Historical note, kept as a warning: an earlier fetch of the **wrong** table, t05, returned different
construction numbers that were almost certainly fabricated by the summarizer. Always confirm which
table you are reading.) Wages [amount] plus benefits [amount] is [amount], one cent over the published
[amount] total — that is BLS's own rounding, not an error here.

**Do not double-count PTO.** ECEC figures are stated **per hour worked**, verbatim from the release,
so paid leave is already spread across worked hours inside that [amount] and [amount]. Adding a PTO
loading on top of an ECEC-derived benefit percentage counts it twice. (The "per hour worked" phrase
is BLS's; the double-count warning is a reading of the methodology, not a BLS statement.)

---

## 4. Workers comp classification — what to confirm, and what never to assert

### 4.1 The carpentry codes in scope for a maintenance contractor

| Code | Scope |
|---|---|
| 5403 | Carpentry—NOC. "covers general carpentry work not otherwise classified in the Basic Manual" |
| 5645 | Carpentry—Detached One or Two Family Dwellings |
| 5437 | Carpentry—Installation of Cabinet Work or Interior Trim |

### 4.2 The rule that decides how a [Your Company] crew is actually classified

Scopes 5645, verbatim:

> "Merely performing singular operations such as repairing or replacing cabinets or installing
> wallboard does not constitute work to be classified to Code 5645. These singular repair operations
> are assigned to the appropriate classifications representing their specific trades."

Read plainly: a commercial maintenance crew doing one-trade repairs is classified **by trade**, job
by job. There is no single blanket carpentry code that covers a maintenance contractor's mixed work.

### 4.3 Why this skill refuses to name [Your Company]'s code

Both Scopes 5403 and 5645 list **[Your Service Area]** in the "State Exceptions to the National Code" line. [Your Service Area]
has its own exception to the national scope of these codes, and the text is behind NCCI's paywall.
Any class-code question is answered by [Your Company]'s carrier or agent, in writing. Never by this skill.

### 4.4 Division of payroll — a records rule that is also a pricing control

NCCI's own scope language for 5403 contains the principle, verbatim:

> "When no separation of payroll exists, the payroll for the entire building raising or moving
> operation must be assigned to Code 5703 or the highest rated classification applicable, whichever
> is greater."

That is one specific instance. The generalization — that without verifiable per-class payroll
records **all** payroll goes to the highest-rated class on the job — is corroborated by a state
regulator's published final order, which held that absent verifiable payroll records payroll

> "must be assigned to the highest rated classification exposure"

and defined the standard:

> "verifiable payroll records [must] include an accurate and complete description of the work
> performed that would enable the insurer to determine the correct Classes. If the time cards...
> contain inaccurate descriptions of the work performed, then the payroll records are not
> verifiable."

**That order applies Oregon's rule (OAR [phone]), not [Your Service Area]'s.** It is corroboration of the
principle, not [Your Service Area] authority. The [Your Service Area]-filed Basic Manual division-of-payroll text was not
obtained.

**The pricing consequence holds either way:** time cards that describe work by trade, accurately,
protect [Your Company]'s premium at audit. Vague time cards can push every hour into the highest-rated class,
which raises the workers comp line in the burden table after the job is already sold.

---

## 5. Utilization — measure it, never borrow it

```
Utilization = hours invoiced to customers ÷ hours paid
```

Run it per employee and per quarter from [Your Company]'s own timesheets and invoices.

**Negative finding, stated plainly: there is no primary or trade-association source establishing a
billable-utilization benchmark for small commercial maintenance contractors.** Every "65–85%
technician utilization" figure locatable traces to field-service software vendors' marketing blogs —
FieldEdge, ServiceTitan, Zigaflow, SubcontractorHub — none of which state a sample, a method, or a
date. The companies publishing the number sell the software that measures it. Treat any figure from
them as marketing copy, and never put one in a quote or a proposal.

**What can honestly be said about the non-billable side**, because it rests on statute rather than
on a survey:

- 29 CFR 785.38 forces shop-to-site and site-to-site travel onto payroll.
- 29 CFR 785.36 forces emergency call-out travel onto payroll.
- [state statute] and [state statute] can price some of those hours at 1.5×.

And the arithmetic (INFERENCE, verifiable): because loaded cost is divided by billable hours, moving
from 70% to 60% utilization raises the required rate by 16.7% at identical wages
(1 ÷ 0.60 ÷ (1 ÷ 0.70) = 1.1667). **Utilization moves the rate more than the wage does.** The 70%
and 60% figures are illustrative; the relationship is not.

---

## 6. The billing-rate distinction, stated by a public owner

WSDOT, verbatim:

> "There is a difference between labor costs and market billing rates for services provided on an
> hourly basis. A billing rate includes overhead, profit, and salary while a wage or labor rate is a
> raw labor cost."

And the divisor convention, verbatim:

> "For a salary employee, the annual salary divided by 2,080 hours establishes the standard hourly
> rate used for billing on WSDOT Negotiated Hourly Rate Agreements."

The last five words are load-bearing: this is that agency's stated convention for its own
consultant agreements, not a general rule for service contractors.

**2,080 is a paid-hours divisor.** For a service contractor whose techs do not bill every paid hour,
it is the wrong denominator for a cost rate — use worked hours for cost per worked hour, and billable
hours for the number a price is built on. (The judgement that 2,080 is the wrong denominator here is
this reference's, not WSDOT's.)

**A published worked build-up, for shape only:** WSDOT's Negotiated Hourly Rate table shows
Engineer 1 at Direct Labor [amount] + ICR 120% ([amount]) + Fixed Fee 30% ([amount]) = Billing Rate [amount] —
a 2.5× wage-to-bill multiple inside a real published methodology. It is a Washington State A&E
consultant framework. **Never transplant that multiple into a [Your Company] rate.**

---

## Sources

- IRS Publication 15 (2026) — https://www.irs.gov/publications/p15
- IRS Topic No. 751 — https://www.irs.gov/taxtopics/tc751
- [Your Service Area] Office of Unemployment Insurance — [example-state source]
- [Your Service Area] OUI taxable wage base — [example-state source]
- [Your Service Area] OUI tax rate schedules — [example-state source]
- [state statute] — [example-state source]
- [state statute] — [example-state source]
- NCCI, [Your Service Area] State Advisory Forum 2025 — https://www.ncci.com/Articles/Documents/II_StateAdvisoryForumState_KY_2025.pdf
- NCCI Scopes 5403 — https://www.ncci.com/manual_revisions/Scopes/scopes/5403/2013-07-01/revision.htm
- NCCI Scopes 5645 — https://www.ncci.com/manual_revisions/Scopes/scopes/5645/2011-02-01/revision.htm
- Oregon DFR Final Order, Bighorn Construction Solutions LLC, INS-WCA 18-06-008 — https://dfr.oregon.gov/AdminOrders/actions_2019/18-JOB-EXAMPLE-construction-20190913.pdf
- BLS ECEC news release, June 2026 — https://www.bls.gov/news.release/ecec.nr0.htm
- BLS ECEC Table 4 — https://www.bls.gov/news.release/ecec.t04.htm
- WSDOT, Direct Labor and Billing Information — https://wsdot.wa.gov/sites/default/files/2023-04/Direct-Labor-Billing-Information.pdf
- 29 CFR part 785 — https://www.ecfr.gov/current/title-29/subtitle-B/chapter-V/subchapter-B/part-785
