# T2 two-way comparison: AuraTax and TaxCycle

**Date:** 2026-11-30
**Subject:** T2 has no published rule book like AT1's Chapter 3. This report compares the T2 rules taken from two
certified products, **AuraTax** and **TaxCycle**, line by line. It shows where they support each other, and where a
line needs a check against the CRA form.
**Sources:**
- AuraTax 2.3.33 desktop: form data, calculator code and validators
  ([`../../auratax/2026-11-28-t2-rules-draft/`](../../auratax/2026-11-28-t2-rules-draft/README.md)).
- TaxCycle 16.1.16241, 2025 modules: calculation code, form layouts and review rules, decompiled with ILSpy.
- The team's form registry (`forms/registry.tsv`) for build buckets; CRA form text (`sources/cra-forms/extracted/`)
  for the one apparent disagreement that was followed up.
**Status:** analysis done. This is a report for later decisions, not a rule set.

**Not a primary source.** Both products are other vendors' readings of the forms. Nothing here may be copied into
ca-tax, the BE or the FE. The CRA form decides, and CRA's T2 specifications replace all of this when they arrive.
TaxCycle's decompiled code is kept outside every repository.

**Calibration from AT1.** The same method was graded against AT1 Chapter 3 in
[`../2026-11-29-at1-three-way-comparison/`](../2026-11-29-at1-three-way-comparison/README.md). There, when both
products named fields, they shared at least one on **89%** of lines (211 of 236). On 130 rules, both named every field
Chapter 3 names.

## How the comparison works

1. **Each product's rules were rebuilt for every T2 line:**
   - calculations;
   - presence and format rules;
   - the product's checks and their messages.
2. **For each line, the comparison lists the numbered lines each product's rule names.** That includes lines
   named inside check messages, which TaxCycle writes as "line 005597" (Sch 5, line 597) or "Schedule 1, line 344".
3. **Carried amounts count as the same field.** T2 line 724 is a copy of Sch 43 line 270 in both products, so a
   rule naming either one names the same figure. 131 such plain copies were followed. That changed one result:
   T2 line 325.
4. **Each line gets one category:**
   - **share a line**: both name lines and share at least one;
   - **different lines**: both name lines but share none;
   - **same schedule only**: at least one names only a schedule, and it's the same schedule;
   - **not comparable**: both have a rule but nothing to match automatically, usually because one names only its own
     working amounts;
   - **only AuraTax**, **only TaxCycle** or **neither** has a rule.
5. **The test is about which fields a rule involves.** It doesn't check the arithmetic. Like the AT1 test, it misses
   rules that are right but written through a product's internal fields.

## Coverage first

| | Lines |
|---|---|
| T2 lines AuraTax lists (141 schedules) | 6,291 |
| T2 lines TaxCycle's layouts give a line number for (126 schedules) | 3,617 |
| **In both, and compared below** | **3,544** |
| AuraTax lines with no TaxCycle line number | 2,747 (548 of them have an AuraTax rule) |
| TaxCycle lines AuraTax doesn't list | 73 (51 of them on Sch 89) |

Most of the 2,747 are in a few places:

| Schedule | Lines | Why |
|---|---|---|
| Sch 150, Sch 151 (insurance companies) | 600, 399 | Not investigated. |
| GIFI: Sch 125, 100, 101 | 381, 332, 332 | TaxCycle keys GIFI by GIFI code, not line number. |
| T661 (Sch 32) | 121 | TaxCycle keeps T661 as a separate form. Its fields aren't mapped to lines yet. |
| Sch 77 (clean electricity ITC) | 82 | Not investigated. |

So this comparison covers the core return, the CCPC schedules and most provincial schedules well. It says little
about GIFI, T661 or the insurance schedules.

## Headline numbers

Over the **3,544 lines in both**:

| | Lines |
|---|---|
| Both have a rule | **1,176** (33%) |
| — both name lines and share at least one | **569** |
| — both name lines and share none | 58 |
| — same schedule only | 117 |
| — not comparable | 432 |
| Only AuraTax has a rule | 332 |
| Only TaxCycle has a rule | 756 |
| Neither has a rule | 1,280 |

- **Where both products name lines, they share at least one on 569 of 627 lines (91%).** That's about the same rate
  as AT1 (89%), where the products could also be checked against Chapter 3.
- **None of the 58 "different lines" cases is a confirmed contradiction.** Each was read. One that looked like a
  contradiction (Sch 130 line 150) was an error in my extractor, now fixed. See "Things found along the way".
- **Checks:** TaxCycle has a check on 809 of these lines, AuraTax on 200, and both on 76. For T2, TaxCycle's
  review rules are the richer source of checks.

By build bucket:

| Bucket | Lines in both | Share a line | Different lines | Same schedule only | Not comparable | Only AuraTax | Only TaxCycle | Neither | No TaxCycle line |
|---|---|---|---|---|---|---|---|---|---|
| core | 568 | 89 | 16 | 110 | 93 | 49 | 109 | 102 | 773 |
| ccpc | 409 | 54 | 2 | 2 | 45 | 63 | 95 | 148 | 363 |
| common | 215 | 24 | 4 | 3 | 39 | 30 | 25 | 90 | 15 |
| provincial | 1,148 | 216 | 12 | 0 | 128 | 126 | 239 | 427 | 109 |
| specialized | 951 | 164 | 18 | 2 | 102 | 56 | 192 | 417 | 1,135 |
| retired | 51 | 5 | 2 | 0 | 10 | 1 | 11 | 22 | 0 |
| not in registry | 202 | 17 | 4 | 0 | 15 | 7 | 85 | 74 | 352 |
| **All** | **3,544** | **569** | **58** | **117** | **432** | **332** | **756** | **1,280** | **2,747** |

The core bucket's "No TaxCycle line" figure is mostly GIFI (Sch 100 and 125).

## Examples, category by category

### 1. Both products name the same lines (569)

The strongest evidence available for T2 until CRA's specifications arrive.

| Line | AuraTax | TaxCycle |
|---|---|---|
| T2 line 325, Part VI.1 tax deduction | 3.5 × T2 line 724 | 3.5 × Sch 43 line 270, rounded up |
| Sch 4 line 780, closing balance of restricted farm losses | Opening amount + line 710 − line 730; 0 if negative | The same, with `max0` |
| Sch 1 line 500, total of lines 101 to 199 | Sum of lines 101 to 199 | The same sum |
| Sch 5 line 597, New Brunswick R&D credit | Must equal Sch 360 line 190 | Sch 360 line 190, when New Brunswick is a jurisdiction |
| T2 line 334, farm losses of previous years | Must equal Sch 4 line 330, with a condition on net income | Must equal Sch 4 line 330 |

T2 line 325 is the carried-amount case: both products fill line 724 from Sch 43 line 270, so the two rules use the
same figure.

### 2. The products name different lines (58)

Read one by one, they fall into five kinds. The appendix lists all 58.

| Kind | Lines | Example |
|---|---|---|
| **Same figure, different fields.** One names a line; the other a working amount, an internal field, or another line carrying the same amount. | 25 | Sch 510 line 220 (Ontario CMT, current tax provision). AuraTax takes GIFI line 9990. TaxCycle takes Sch 1 line 101, which both products fill from GIFI 9990. |
| **Different parts of the rule.** Each checks or requires something different on the same line. | 23 | Sch 12 claim lines (10 lines). AuraTax requires the pool lines on the same part. TaxCycle checks that a Sch 1 deduction (lines 340 to 345) has a matching Sch 12 claim. Both checks are useful. |
| **Same field, named differently by the AuraTax draft.** | 5 | Sch 5 line 462 (Ontario interactive digital media credit). Both take Sch 560 line 620. The AuraTax draft writes "line 620" without the schedule when it sums over copies of Sch 560. |
| **Source and destination.** One product computes the amount on line A and copies it to line B; the other the reverse. | 2 | Sch 20 lines 223 and 118. |
| **Check on the CRA form.** Couldn't be settled from the rules alone. | 3 | Sch 33 line 690 (taxable capital employed in Canada), T2 line 760 (net provincial tax), Sch 311 line 120 (NL green technology credit limit). |

### 3. Same schedule only (117)

Mostly the jacket's "is this schedule attached?" questions, which both products tie to the schedule:

| Line | AuraTax | TaxCycle |
|---|---|---|
| T2 line 161, associated CCPC not electing under s. 127(10.32), claiming the expenditure limit? | If filled, Sch 49 must be included | Yes when Sch 49 is used; checks that Sch 49 is completed |
| Sch 5 line 406, Ontario M&P tax credit | Must equal a Sch 502 working amount (2N) | A Sch 502 internal field, when Ontario is a jurisdiction |

### 4. Not comparable (432)

Often the same formula through fields that can't be matched automatically:

| Line | AuraTax | TaxCycle |
|---|---|---|
| Sch 31 line 240, qualified property × 10% | 0.1 × line 235 | 10% of an internal Sch 31 field, rounded up |
| T2 line 038, foreign postal code | Checks it's present for Canada and the US | Formats it from the client's Info screen |

### 5. Only AuraTax has a rule (332)

Mostly format and range rules, which TaxCycle enforces in its screens rather than in its rules:

- Sch 9 line 550, percentage of common shares owned: must be 100 or less.
- Sch 24 line 500, business number: business-number format.
- Sch 88 line 110, website address: must begin with `http://` or `https://`.

### 6. Only TaxCycle has a rule (756)

Mostly amounts TaxCycle fills from its own screens and worksheets:

- T2 line 015, city: from the Info screen.
- Sch 1 line 122, non-deductible automobile expenses: from the automobile worksheet.
- Sch 27 line 120, active business income: from Sch 7.

### 7. Neither has a rule (1,280)

Mostly plain input lines, such as names, dates, and amounts typed from the financial statements.

## Things found along the way

1. **TaxCycle's table columns are now mapped.** TaxCycle writes table columns as
   `<MoneyEdit Field.LineNumber="310" Field="{FieldBinding …}">` inside `<Table Items="{Expanding Partnership}">`. The
   first line map read only plain fields. Reading tables raised TaxCycle's T2 line map from 2,758 to 3,617 lines.
2. **Sch 130 line 150 was my extractor's error, not TaxCycle's.**
   - The CRA form says line 150 is the "Total of column 6", and column 6 is line 149.
   - AuraTax totals line 149. My first TaxCycle draft showed it totalling line 154.
   - TaxCycle's own code totals line 149 (`DeniedRAIFETable.Sum(row => row.Share)`). My extractor had given two
     lambdas in the same method, both with a parameter called `row`, the same table.
   - Fixing the scoping changed 853 extracted records.
3. **Check messages are now read for line references,** in both of TaxCycle's styles ("line 005597" and
   "Schedule 1, line 344").
4. **AT1 knock-on.** The same fixes slightly improve TaxCycle's AT1 grading:
   - rules naming all of Chapter 3's fields: 137 → 141 of 541 (25% → 26%);
   - some fields: 81 → 85;
   - a rule on 436 → 447 lines.

   The AT1 report has been updated with these figures.

Known gaps that remain:

- **Fields without line numbers on one side.** TaxCycle's GIFI and T661 fields, and its internal fields generally,
  have no line number. Neither do AuraTax's working amounts ("amount 8A").
- **One shared-row artefact remains in TaxCycle** (Sch 1 line 101).
- **Line references in check messages are read by pattern,** so a few may be missed or misread.

## How to use this for T2

| Situation for a T2 line | Treat it as |
|---|---|
| Both products name the same lines | Well supported. Still confirm against the CRA form before ca-tax uses it. |
| Only one product has a rule | A lead. Check it against the CRA form. |
| The products name different lines | Usually explained by the five kinds above. The three "check on the CRA form" lines need a reading of the form. |
| Neither has a rule | Usually a plain input line. Otherwise a gap to check in CRA's guide (T4012) or the legislation. |
| No TaxCycle line number (GIFI, T661, insurance schedules) | AuraTax only. This comparison adds nothing there. |

## Where the material is

| What | Where |
|---|---|
| AuraTax T2 draft | `validation/auratax/2026-11-28-t2-rules-draft/` (in the KB) |
| TaxCycle T2 draft | `TaxFoundry/taxcycle-code/2025/t2-draft/` (local only) |
| Line-by-line comparison | `TaxFoundry/taxcycle-code/2025/t2-compare/` (local only): `comparison.csv`, `by-schedule.csv`, `comparison.json` |
| Tools | `TaxFoundry/taxcycle-code/tools/`: `TcExtract` (C# extraction), `tc_draft.py` (draft), `compare_t2.py` (this comparison) |
| TaxCycle decompiled code | `TaxFoundry/taxcycle-code/2025/` (local only; never commit) |

## Appendix: the 58 lines where the products name different lines

"AuraTax names" and "TaxCycle names" give schedule/line. A line named only inside a check message counts.

| Line | Caption | Kind | AuraTax names | TaxCycle names |
|---|---|---|---|---|
| Sch 001 line 118 | Scientific research expenditures deducted per financial s… | Same figure, different fields | 001/400, 032/400 | 001/411 |
| Sch 001 line 315 | Payments made for allocations in proportion to borrowing… | Same figure, different fields | 200/217 | 017/100, 017/110, 017/200, 017/210, 017/300, 017/310 |
| Sch 001 line 411 | SR&ED expenditures claimed in the year on line 460 from F… | Same figure, different fields | 032/460 | 001/118, 032/300, 032/305, 032/310, 032/320, 032/325, … |
| Sch 004 line 510 | Current-year listed personal property loss | Same figure, different fields | 006/650 | 006/630, 006/640 |
| Sch 005 line 100 | Enter the regulation that applies (402 to 413) from page 1. | Different parts of the rule | 005/750 | 200/750 |
| Sch 005 line 255 | Net provincial and territorial tax payable or refundable… | Same figure, different fields | 200/205, 200/750 | 005/209, 005/214, 005/224, 005/229, 005/234, 005/239, … |
| Sch 005 line 456 | Ontario computer animation and special effects tax credit… | Same field (draft naming) | 005/611, 554/300 | 554/611 |
| Sch 005 line 460 | Ontario production services tax credit (from Schedule 558) | Same field (draft naming) | 005/720, 558/300 | 558/720 |
| Sch 005 line 462 | Ontario interactive digital media tax credit (from Schedu… | Same field (draft naming) | 005/620, 560/300 | 560/620 |
| Sch 005 line 466 | Ontario book publishing tax credit (from Schedule 564) | Same field (draft naming) | 005/550 | 564/550 |
| Sch 005 line 470 | Ontario business-research institute tax credit (from Sche… | Same figure, different fields | 568/100, 568/105, 568/200 | 568/405 |
| Sch 005 line 472 | Ontario regional opportunities investment tax credit (fro… | Same figure, different fields | 570/340 | 570/472 |
| Sch 012 line 115 | Claim for the year under Regulation 1201 | Different parts of the rule | 012/101, 012/105 | 001/344, 012/140, 012/170 |
| Sch 012 line 140 | Claim for the year under Regulation 1202(2) | Different parts of the rule | 012/126, 012/130, 012/132 | 001/344, 012/115, 012/170 |
| Sch 012 line 170 | Claim for the year under Regulation 1203(1) | Different parts of the rule | 012/150, 012/155, 012/160 | 001/344, 012/115, 012/140 |
| Sch 012 line 245 | Current-year claim under subsections 66.1(2)  or 66.1(3)… | Different parts of the rule | 012/200, 012/205, 012/206, 012/210, 012/215, 012/217, 012/220 | 001/341, 012/295 |
| Sch 012 line 295 | Current-year claim per subsections 66.1(2) or 66.1(3) and… | Different parts of the rule | 012/250, 012/255, 012/260, 012/265 | 001/341, 012/245 |
| Sch 012 line 345 | Current-year claim under subsections 66.2(2) and 66.7(4) | Different parts of the rule | 012/300, 012/303, 012/304, 012/305, 012/310 | 001/340, 012/395 |
| Sch 012 line 395 | Current-year claim under subsections 66.2(2) and 66.7(4) | Different parts of the rule | 012/350, 012/355, 012/357 | 001/340, 012/345 |
| Sch 012 line 445 | Current-year claim under subsections 66.4(2) and 66.7(5) | Different parts of the rule | 012/400, 012/405, 012/410, 012/415 | 001/342, 012/495 |
| Sch 012 line 495 | Current-year claim under subsections 66.4(2) and 66.7(5) | Different parts of the rule | 012/450, 012/455, 012/460 | 001/342, 012/445 |
| Sch 012 line 520 | Current-year claim under subsections 66(4) and 66.7(2) | Different parts of the rule | 012/500, 012/510 | 001/345, 012/570, 012/620, 012/670, 012/720, 012/770 |
| Sch 012 line 570 | Current-year claim under subsections 66(4) and 66.7(2) | Different parts of the rule | 012/550, 012/555, 012/560 | 001/345, 012/520, 012/620, 012/670, 012/720, 012/770 |
| Sch 017 line 501 | Taxable income for the tax year | Same figure, different fields | 200/217 | 200/360 |
| Sch 020 line 223 | Allowance for investments in property in Canada claimed f… | Source vs destination | 020/222, 097/300 | 020/118 |
| Sch 020 line 665 | Allowance of an authorized foreign bank for investments i… | Source vs destination | 020/660, 097/300 | 020/118 |
| Sch 024 line 100 | Type of operation | Different parts of the rule | 024/113 | 024/200, 024/300, 200/071, 200/072 |
| Sch 027 line 205 | Cost of manufacturing and processing capital (MCA) | Same figure, different fields | 027/140 | 027/206, 027/210 |
| Sch 027 line 306 | ZETM cost of labour (MLB) | Same figure, different fields | 027/160 | 027/305, 027/310 |
| Sch 031 line 101 | Is the corporation a qualifying corporation? | Different parts of the rule | 031/650 | 200/231, 200/652, 200/780 |
| Sch 033 line 690 | Taxable capital employed in Canada | Check on the CRA form | 033/500 | 033/610 |
| Sch 035 line 521 | Total of amounts described in subclause 181.3(1)(c)(ii)(A… | Same figure, different fields | 035/190 | 035/102, 035/109, 035/202, 035/210, 035/301, 035/331, … |
| Sch 035 line 524 | Total of amounts described in subclause 181.3(1)(c)(ii)(A… | Same figure, different fields | 035/190 | 035/102, 035/109, 035/521, 035/522, 035/523, 035/530 |
| Sch 038 line 884 | Part I tax credit applied from: previous years | Different parts of the rule | 038/120 | 042/120, 042/220 |
| Sch 047 line 620 | Canadian film or video production tax credit (amount L in… | Same figure, different fields | 047/330, 047/335, 047/340, 047/345, 047/350, 047/421 | 200/796 |
| Sch 060 line 253 | Who prepared the responses for Section B? – Employee dire… | Different parts of the rule | 060/254 | 060/255, 060/257 |
| Sch 067 line 120 | Income deduction of the corporation | Same figure, different fields | 067/110 | 067/050 |
| Sch 200 line 063 | Has there been an acquisition of control resulting in the… | Different parts of the rule | 200/065 | 200/066, 200/071, 200/076 |
| Sch 200 line 070 | Is this the first year of filing after incorporation? | Different parts of the rule | 200/080 | 024/100 |
| Sch 200 line 082 | Is the non-resident corporation claiming an exemption und… | Different parts of the rule | 200/300 | 097/300 |
| Sch 200 line 760 | Net provincial or territorial tax payable (except Quebec… | Check on the CRA form | 200/085 | 005/255, 200/750 |
| Sch 200 line 780 | Investment tax credit refund from Schedule 31 | Same figure, different fields | 031/310, 031/610 | 200/231, 200/652 |
| Sch 311 line 120 | Tax credit limit allocated to the corporation | Check on the CRA form | 311/050, 311/110 | 311/100 |
| Sch 380 line 126 | Line 107 in Part 1 × 15% | Same figure, different fields | 380/107 | 380/123, 380/124, 380/130, 380/140, 380/901, 380/902, … |
| Sch 388 line 900 | Manitoba film and video production tax credit | Same figure, different fields | 388/340 | 388/204 |
| Sch 390 line 103 | Non-refundable credit | Different parts of the rule | 390/100, 390/101, 390/102 | 390/104 |
| Sch 390 line 104 | Refundable credit | Different parts of the rule | 390/100, 390/101, 390/102 | 390/103 |
| Sch 422 line 530 | Total BC labour expenditure for the previous tax year | Different parts of the rule | 422/535 | 422/405, 422/505, 422/515, 422/516, 422/520, 422/521, … |
| Sch 422 line 755 | DAVE BC labour expenditure for the tax year | Same figure, different fields | 422/735 | 422/302 |
| Sch 508 line 200 | Ontario SR&ED expenditure pool × 4.5% | Same figure, different fields | 508/120 | 508/100, 508/110, 508/201, 508/202 |
| Sch 508 line 201 | Ontario SR&ED expenditure pool × rate | Same figure, different fields | 508/120 | 508/100, 508/110, 508/200, 508/202 |
| Sch 508 line 202 | Ontario SR&ED expenditure pool × 3.5% | Same figure, different fields | 508/120 | 508/100, 508/110, 508/200, 508/201 |
| Sch 510 line 220 | Provision for current income taxes/cost of current income… | Same figure, different fields | 125/9990 | 001/101 |
| Sch 510 line 222 | Provision for deferred income taxes (debits)/cost of futu… | Same figure, different fields | 125/9995 | 001/102 |
| Sch 510 line 322 | Provision for deferred income taxes (credits)/benefit of… | Same figure, different fields | 125/9995 | 001/102 |
| Sch 568 line 200 | Was the corporation associated at any time in the tax yea… | Different parts of the rule | 568/300, 568/305, 568/310, 568/315 | 005/470 |
| Sch 568 line 405 | Total qualified expenditures for all eligible contracts i… | Same field (draft naming) | 568/310 | 005/470 |
| Sch 572 line 106 | Ontario made manufacturing investment tax credit | Same figure, different fields | 572/125, 572/130 | 005/474 |

