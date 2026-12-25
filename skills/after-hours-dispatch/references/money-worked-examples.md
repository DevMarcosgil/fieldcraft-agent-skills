# Money — worked DEMO examples and buyer clauses

Detail file for `full-source.md` §9. Open when pricing an after-hours offer,
reading a buyer's pricing form, or checking whether a call covers its cost.

🔴 **Every dollar figure here is a PLACEHOLDER or a DEMO number. None is the
company's rate; there was no published after-hours rate card as of
2026-09-09.** Placeholders are `[[P1]]`…`[[P8]]`; worked-example figures carry
a `DEMO` tag on every figure. If a `DEMO` number reaches a customer quote,
that is a defect. `service-job-pricing` owns the real rates (cost-of-an-hour worksheet, burden,
utilization, premium multiplier, minimums, travel, markup). Buyer premium
columns: Hyattsville regular/OT/holiday; UK normal Mon–Fri 7am–5pm vs
emergency/holiday Fri 5pm–Mon 7am (whole weekend, daylight included); UMaine
regular Mon–Fri 7am–3pm vs OT/weekend/holiday.

## What one call bills — worked example

```
Billed = [[P3]] call-out fee
       + ( max(hours on site, [[P4]]) x [[P1]] )
       + travel per [[P5]]
       + ( materials at cost x (1 + [[P6]]) )
```

```
[[P3]] call-out fee ................... $  150.00  DEMO
[[P4]] minimum billable ............... 4 hours    DEMO
[[P1]] after-hours rate ............... $  135.00  DEMO /hr
actual time on site ................... 2.5 hours
billable hours = max(2.5, 4) .......... 4 hours
labor = 4 x [amount] DEMO .............. $  540.00  DEMO
travel: 28 mi x [amount] DEMO /mi ........ $   25.20  DEMO
materials at cost ..................... $   80.00  DEMO
markup 20% DEMO ....................... $   16.00  DEMO
                                        ---------
INVOICE ............................... $  811.20  DEMO
```

## The same call under a buyer who pays for less

- **UMaine, verbatim:** *"Quoted prices shall be all inclusive. Included, but
  not limited to in the pricing, shall be transportation and trip charges,
  tools, expendables and small materials packages. Because these charges are
  included in the quoted prices, travel time shall not be charged. All hourly
  rates begin when work commences on site... Fuel surcharges will not be
  allowed."*
- **DC DGS, verbatim:** *"All Material and Supplies shall be furnished to the
  District at Contractor cost. As noted in Section B.2.1.a) above, the
  District will not grant or accept any mark-up for overhead and profit tied
  to the Contractor's materials and supplies."* And the hourly rate must
  absorb everything: *"the hourly rates shall be sufficient to cover all of
  the costs necessary to provide services including, but not limited to, all
  labor, supplies, permits, tools, vehicles, transportation, lifts, travel to
  and from work sites, per diem, subcontractor costs."*

```
Same call, buyer pays no travel and no markup — EVERY FIGURE IS DEMO:
call-out fee (if their form even has one) ... $  150.00 DEMO
labor 4 x [amount] DEMO ...................... $  540.00 DEMO
travel ...................................... $    0.00
materials at cost ........................... $   80.00 DEMO
                                              ---------
INVOICE ..................................... $  770.00 DEMO   (-[amount] DEMO)
```

If the buyer's form has no call-out fee line at all, the same call bills
[amount] DEMO — a **23.6% drop from the first version on identical work.** That
gap is the whole argument for reading the pricing form before quoting a rate.
The after-hours model has to survive a buyer who pays for none of the drive.

## The minimum-hours trap — the buyer may get to pick

UMaine, verbatim: *"If eight (8) continuous work hours are requested by the
University, the University shall not pay any mobilization/demobilization fees.
In the event less than eight (8) hours of work are required by the University,
the University shall have the option to either pay for a minimum of eight (8)
hours or pay the hourly rate plus any mobilization/demobilization charge,
whichever is less."*

```
Two-branch check, run it before signing — EVERY FIGURE IS DEMO:
Branch A: 8-hr minimum = 8 x [amount] DEMO ...................... [amount] DEMO
Branch B: hourly + mob = (2.5 x [amount] DEMO) + [amount] DEMO ... $  487.50 DEMO
Buyer picks the lesser ......................................... $  487.50 DEMO
```

A vendor-favorable "4-hour minimum" is not a given. Alameda USD asks for the
minimum openly — *"Must provide hourly rates and minimum for regular time,
nights, weekends, and holidays"* — so disclose it, but price as if the buyer
will take the cheaper branch.

## Does the call cover its own cost

```
Contribution = billed
             - ( hours paid x [[P7]] )
             - ( [[P8]] / calls per week )
             - vehicle & fuel
```

```
Worked — EVERY FIGURE IS DEMO:
billed (above) .................................... $  811.20 DEMO
tech paid 4 hrs (travel + on site) at
  [[P7]] [amount] DEMO burdened night cost .......... -[amount] DEMO
[[P8]] stipend [amount] DEMO /week, 1.5 calls/week .. -[amount] DEMO
vehicle + fuel .................................... -$ 22.00 DEMO
                                                    ----------
CONTRIBUTION ...................................... $  343.87 DEMO
```

**The point of the math is not the answer, it is the third line.** The stipend
is paid every week whether the phone rings or not, and real call volume is
low. Hyattsville tells bidders to *"Assume 10-12 emergency or after-hours
calls over the course of a year, evenly split between after-hours and
emergency."* At 11 calls a year, a [amount]/week DEMO stipend is roughly [amount]
DEMO of standby cost per call — several times the contribution above. **A
single-building after-hours contract does not pay for a staffed rotation; a
portfolio might.** Ask every buyer for their real volume before pricing 24/7
coverage (`portfolio-account-targeting` §5 carries the script).

## The cost of not answering

```
Missed the window, Hyattsville repricing rule — EVERY FIGURE IS DEMO:
emergency rate 4 x [amount] DEMO ([[P1]]) ....... $  540.00 DEMO
regular rate   4 x $ 85.00 DEMO ([[P2]]) ....... $  340.00 DEMO
lost on this call .............................. $  200.00 DEMO
```

Plus the miss lands in the buyer's work-order system and gets read back at the
annual review. There is no line item for that.

## Proper invoice and invoice clocks

DC DGS's "proper invoice" list: contractor name, federal tax ID and invoice
date; contract number and invoice number; the buyer's PO number; description,
price, quantity and the date(s) services were performed; other supporting
documentation as required; name, title, telephone and complete mailing address
of the official to whom payment is sent; and the name, title and phone of the
person who prepared the invoice. Clocks differ — DC DGS allows a detailed
invoice within thirty (30) days of completion of work; Alameda USD requires
invoices no later than ten (10) working days following completion and demands
the specific purchase order number and District Work Order number.
