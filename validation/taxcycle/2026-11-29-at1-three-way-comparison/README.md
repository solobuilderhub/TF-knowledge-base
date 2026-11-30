# AT1 three-way comparison: Chapter 3, AuraTax and TaxCycle

**Date:** 2026-11-29
**Subject:** Can rules taken from two certified products stand in for a published specification? This compares the
AT1 rules taken from **AuraTax** and from **TaxCycle** with TRA's real AT1 Chapter 3, line by line, before the
same method is used for T2, which has no Chapter 3.
**Sources:**
- TRA AT1 Chapter 3 v2026.4, through the KB's verbatim rule book (`knowledge-base/formulas/at1/`).
- AuraTax 2.3.33 desktop: its form data, calculator code and validators
  ([`../../auratax/2026-11-28-at1-rules-draft/`](../../auratax/2026-11-28-at1-rules-draft/README.md)).
- TaxCycle 16.1.16241, 2025 modules: calculation code, AT1 filing map, review rules and form layouts, decompiled
  with ILSpy.
**Status:** analysis done. This is a report for later decisions, not a finished rule set.
**Updated 2026-11-30:** TaxCycle figures were recomputed after two extractor fixes made for the T2 comparison
([`../2026-11-30-t2-two-way-comparison/`](../2026-11-30-t2-two-way-comparison/README.md), "Things found along the
way"). One fix reads table columns; the other scopes lambda parameters. Most figures moved by a few rules; the
conclusions are unchanged.

**Not a primary source.** Both products are other vendors' readings of the forms. Nothing here may be copied into
ca-tax, the BE or the FE. Chapter 3 decides. TaxCycle's decompiled code is kept outside every repository.

## How the comparison works

1. **Each product's rules were rebuilt** for every AT1 line, in Chapter 3's shape:
   - calculations ("Calculate …", "Must equal …");
   - mandatory lines;
   - the product's own checks and messages.
2. **For each line, the grader listed the fields Chapter 3's rule refers to.** For example, line 002's rule "Must
   equal fed 200300" refers to T2 jacket line 300.
3. **It then checked whether each product's rule refers to the same fields.**
   - **"All"** means every field Chapter 3 names appears in the product's rule.
   - **"Some"** means part of them do; **"none"** means none do.
4. **The test is strict, and only about which fields are involved.** It doesn't check whether the arithmetic is right,
   and it misses a rule that is right but written through a product's internal fields. See "What a miss means" below.

## Headline numbers

| | AuraTax | TaxCycle |
|---|---|---|
| Chapter 3 lines the product has | 636 of 662 (96%) | 611 of 662 (92%) |
| Lines where the product has any rule | 80% | 68% |
| Chapter 3 rules naming fields, where the product names **all** of them | 50% | 26% |
| "Must equal" rules covered | 97% | 68% |
| Arithmetic rules covered | 97% | 77% |
| Constraint / presence rules covered | 82% / 74% | 20% / 9% |
| Mandatory lines given (agreeing with Chapter 3; Chapter 3 marks 208) | 36 (35) | **154 (150)** |

The two together, over the **541 Chapter 3 rules that name fields**:

| AuraTax | TaxCycle | Rules |
|---|---|---|
| all | all | **130** |
| all | none | 121 |
| some | some | 57 |
| some | none | 56 |
| all | some | 18 |
| none | all | 11 |
| none | some | 10 |
| none | none | 138 |

- **At least one product names a Chapter 3 field on 403 rules (74%); both do on 205 (38%).**
- **Where both products name fields, they share at least one on 211 of 236 lines (89%).** On the remaining 25, each
  names different fields; see Appendix B.

## Examples, category by category

### 1. Both products match Chapter 3 (130 rules)

The strongest evidence: two independent certified products and the specification agree.

| Line | Chapter 3 | AuraTax | TaxCycle |
|---|---|---|---|
| Sch 12 line 002, net income for federal purposes | "Must equal fed 200300." | Fills it from T2 line 300, and warns if they differ | Must equal T2 line 300 |
| Sch 12 line 083, s.110.5 additions (federal) | "Must equal fed 200355." | Must equal T2 line 355 | Must equal T2 line 355 |

Line 083 is a good test: the **printed** AT1 Schedule 12 says "T2 line 335", which is a typo. Chapter 3, both
products and our own engine all use 355.

The arithmetic also agrees where Chapter 3 states it. For example, Sch 12 line 050 (total federal amount) is the
same in both products:

> (007 + 015 + 019 + 037 + 041) − (005 + 009 + 017 + 021 + 023 + 027 + 029 + 031 + 033 + 035 + 039)

### 2. Only AuraTax matches (121 rules)

Mostly **not** a TaxCycle error. TaxCycle refers to its own internal field, which my line map doesn't translate:

| Line | Chapter 3 | AuraTax | TaxCycle |
|---|---|---|---|
| Jacket line 048, total assets | "Must equal fed 1002599." | Must equal GIFI line 2599 | `S100.CurrentAssetsRow.TotalCurrentYear`: TaxCycle's own name for the same GIFI total |
| Sch 16 line 008, sale of SR&ED assets | "Value must equal fed 032440." | Must equal T661 line 440 | `T661.Expenditures.M[23]`: a T661 field my map has no line number for |
| Jacket line 050, final return? | "If 000039 = 3, then value must = 1. Otherwise … 1 (Yes) or 2 (No) but cannot be blank." | Checks it against line 039 | Yes if the client setup says final year before amalgamation or dissolution |

### 3. Only TaxCycle matches (21 rules)

Here the gap is on AuraTax's side, in my extractor:

| Line | Chapter 3 | AuraTax | TaxCycle |
|---|---|---|---|
| Sch 12 line 060, taxable dividends (Alberta) | "Must equal fed 200320." | Built from a lookup table (`targetByCode['060']`) the extractor doesn't resolve | Must equal T2 line 320 |
| Sch 12 line 062, Part VI.1 deduction (Alberta) | "Must equal fed 200325." | Same lookup table | Must equal T2 line 325 |

### 4. Neither matches (138 rules)

Often **both** products handle the rule, but through screens and checks rather than line numbers:

| Line | Chapter 3 | AuraTax | TaxCycle |
|---|---|---|---|
| Jacket line 031, wind-up of a subsidiary? | "Value = fed 200072. Or if fed 024400, fed 024500, fed 024600 or fed 024700 exist, value must = 1. Otherwise, default value = 2." | Warns if not Yes when federal Sch 24 Part 3 is completed | Copies its client-setup answer, "wind-up of subsidiary" |
| Jacket line 032, first year after amalgamation? | "Value = fed 200071. Or if fed 024200, or fed 024300 exist, value must = 1. Otherwise, default value = 2." | Warns if not Yes when federal Sch 24 Part 2 is completed | Copies its client-setup answer, "first year after amalgamation" |

Others in this group are instructions with no fields to compare, or rules neither product implements. Appendix A shows
where they are: mostly the jacket (30), Schedule 15 (29) and Schedule 18 (29).

### 5. The products name different fields (25 rules)

Rarely a real contradiction. Usually each covers a different part of the same rule, or computes it differently:

| Line | Chapter 3 | AuraTax | TaxCycle |
|---|---|---|---|
| Jacket line 053, date operations ceased | "If 000051=5, date operations ceased must exist. If 000050=2, field must not exist." | Checks it against line 050 (the "must not exist" half) | Checks it against line 051 (the "must exist" half) |
| Sch 21 line 003, net capital losses deducted in the year | "Must equal 021061 x Inclusion Rate. If 021061 is blank, then field must not exist." | Inclusion rate × line 061 | Copies Sch 12 line 066 |

### Mandatory lines

Chapter 3 marks 208 lines mandatory. For example, Sch 12 line 002 must be filed, even as 0.

- **TaxCycle** marks 154 lines mandatory in its filing map, and 150 of them agree with Chapter 3.
- **AuraTax** gives only 36 (35 agree). Its form data doesn't record mandatory lines.

## What a miss means

A "none" or "some" result has four common causes, in rough order of frequency:

1. **Internal fields.** The product writes the rule through its own fields (setup screens, worksheets, totals)
   instead of line numbers. That's right, but it can't be matched automatically (categories 2 and 4).
2. **Extractor gaps.** For example, AuraTax lookup tables and some TaxCycle T661/GIFI fields aren't translated yet
   (categories 2 and 3).
3. **Partial coverage.** A product implements one half of a two-part rule (category 5).
4. **Real differences or gaps.** These are the cases worth a human look. Known so far:
   - **AT1 Sch 20 line 070: AuraTax contradicts itself.** Its calculator default uses fed 002410 + 002520, while its
     own check and Chapter 3 use fed 002310 + 002410 + 002510.
   - **AT1 Sch 29 line 124 (base amount average) and Sch 18 line 088 (proceeds per occurrence):** neither product's
     rule was found.

## How to use this for T2

T2 has no Chapter 3, so the products have to stand in for it:

| Situation for a T2 line | Treat it as |
|---|---|
| Both products name the same fields and agree | Well supported. Still confirm against the CRA form before ca-tax uses it. |
| Only one product has a rule | A lead. Check it against the CRA form. |
| The products name different fields or compute differently | A question. Read both and settle it from the CRA form or guide. |
| Neither has a rule | Usually a plain input line. Otherwise a gap to check in CRA's guide (T4012) or the legislation. |

When CRA's T2 developer specifications arrive, they replace all of this, as Chapter 3 does for AT1.

## Where the material is

| What | Where |
|---|---|
| AuraTax AT1 draft and its grading | `validation/auratax/2026-11-28-at1-rules-draft/` (in the KB) |
| TaxCycle AT1 draft and its grading | `TaxFoundry/taxcycle-code/2025/at1-draft/` (local, outside the KB for now) |
| TaxCycle extractors | `TaxFoundry/taxcycle-code/tools/` (`TcExtract` for C#, `tc_draft.py` for the draft) |
| TaxCycle decompiled code | `TaxFoundry/taxcycle-code/2025/` (local only; never commit) |
| The grader | `validation/auratax/2026-11-28-at1-rules-draft/tools/grade.py` |

## Appendix A: by schedule

Over the Chapter 3 rules that name fields.

| Schedule | Chapter 3 rules naming fields | Both match all | Only AuraTax all | Only TaxCycle all | At least one names some | Neither names any |
|---|---|---|---|---|---|---|
| 000 | 47 | 1 | 9 | 0 | 17 | 30 |
| 001 | 10 | 0 | 3 | 0 | 6 | 4 |
| 002 | 43 | 1 | 21 | 0 | 42 | 1 |
| 003 | 34 | 6 | 3 | 0 | 23 | 11 |
| 004 | 5 | 0 | 0 | 2 | 4 | 1 |
| 010 | 30 | 0 | 16 | 0 | 28 | 2 |
| 012 | 70 | 22 | 21 | 4 | 61 | 9 |
| 013 | 16 | 0 | 0 | 0 | 5 | 11 |
| 015 | 127 | 66 | 13 | 0 | 98 | 29 |
| 016 | 11 | 2 | 7 | 0 | 10 | 1 |
| 017 | 15 | 10 | 5 | 0 | 15 | 0 |
| 018 | 43 | 4 | 5 | 5 | 14 | 29 |
| 020 | 17 | 4 | 5 | 0 | 16 | 1 |
| 021 | 72 | 14 | 30 | 0 | 63 | 9 |
| 029 | 1 | 0 | 1 | 0 | 1 | 0 |

## Appendix B: lines where the two products name different fields

Field codes are program, schedule and line (`T2 200 300` is T2 jacket line 300). Read each with the Chapter 3 rule;
most are partial coverage, not contradictions.

The grader can also put a line on the wrong schedule when a product's text gives the line without its schedule. For
example, on 003/104 AuraTax's "line 068" is the jacket's line 068, not Schedule 3's. The same happens on 004/004 and
004/008, where AuraTax's "line 110" and "line 180" are federal Schedule 21's.

| Line | Name | Chapter 3 names | AuraTax names | TaxCycle names |
|---|---|---|---|---|
| 000/053 | Date Operations Ceased. | AT1 000 050 AT1 000 051 | AT1 000 050 | AT1 000 051 |
| 003/104 | Amount applied to current taxation year | AT1 000 068 AT1 000 070 AT1 000 071 AT1 000 072 AT1 000 074 AT1 003 126 | AT1 003 068 | AT1 000 068 AT1 000 070 AT1 000 072 |
| 003/304 | Amount applied from current taxation year | AT1 000 068 AT1 000 070 AT1 000 072 AT1 003 104 AT1 003 204 AT1 003 306 AT1 003 308 AT1 003 310 AT1 003 336 | AT1 003 068 AT1 003 336 | AT1 000 068 AT1 000 070 AT1 000 072 AT1 003 104 AT1 003 204 |
| 004/004 | Net Foreign investment income. | AT1 004 002 T2 021 110 | AT1 004 110 | T2 021 110 |
| 004/008 | Federal non-business foreign tax credit. | T2 021 180 | AT1 004 180 | T2 021 180 |
| 012/060 | Taxable dividend deductible under ITA section 112, 113  | T2 200 320 | AT1 012 061 | T2 200 320 |
| 012/062 | Part VI.1 tax deduction for Alberta purposes | T2 200 325 | AT1 012 063 | T2 200 325 |
| 012/072 | Limited partnership losses of preceding taxation years  | AT1 021 139 T2 200 335 | AT1 012 073 | AT1 021 139 |
| 012/074 | Taxable capital gains or taxable dividends allocated fr | T2 200 340 | AT1 012 075 | T2 200 340 |
| 012/078 | Prospector’s and grubstaker’s shares for Alberta purpos | T2 200 350 | AT1 012 079 | T2 200 350 |
| 015/045 | Regular Exp.: Add: reclassified from Canadian developme | T2 012 210 | T2 012 210 | AT1 015 099 |
| 015/065 | Successor Exp.: Add: reclassified from Canadian develop | T2 012 255 | T2 012 255 | AT1 015 127 |
| 017/061 | Closing balance for the year: Reserve for doubtful debt | T2 013 120 | T2 013 120 | AT1 017 001 AT1 017 031 |
| 017/063 | Closing balance for the year: Reserve for undelivered g | T2 013 140 | T2 013 140 | AT1 017 003 AT1 017 033 |
| 017/065 | Closing balance for the year: Reserve for prepaid rent | T2 013 160 | T2 013 160 | AT1 017 005 AT1 017 035 |
| 017/069 | Closing balance for the year: Reserve for returnable co | T2 013 200 | T2 013 200 | AT1 017 009 AT1 017 039 |
| 017/071 | Closing balance for the year: Reserve for unpaid amount | T2 013 220 | T2 013 220 | AT1 017 011 AT1 017 041 |
| 018/060 | Subtract: Unapplied listed personal property losses fro | AT1 018 059 AT1 021 115 T2 004 502 | AT1 004 502 AT1 018 059 AT1 018 115 AT1 021 115 T2 004 502 | AT1 021 119 |
| 021/003 | Deduct: Net capital losses deducted in the year | AT1 021 061 | AT1 021 061 | AT1 012 066 |
| 021/005 | Deduct: Taxable dividends deductible | T2 200 320 | T2 200 320 | AT1 012 060 |
| 021/007 | Deduct: Amount of Part VI.1 tax deductible | T2 200 325 | T2 200 325 | AT1 012 062 |
| 021/011 | Deduct: Amount deductible as prospector’s and grubstake | T2 200 350 | T2 200 350 | AT1 012 078 |
| 021/105 | Restricted Farm Losses: Deduct: Total loss carry back t | AT1 010 023 AT1 010 034 AT1 010 036 AT1 010 038 AT1 021 093 AT1 021 095 AT1 021 097 AT1 021 099 AT1 021 101 AT1 021 103 T2 004 941 T2 004 942 T2 004 943 | AT1 021 023 AT1 021 025 | AT1 010 023 AT1 010 025 |
| 021/117 | Listed Personal Property Losses - Current year loss | AT1 018 012 AT1 018 032 AT1 018 052 T2 004 510 | AT1 018 012 AT1 018 032 AT1 018 052 T2 004 510 | AT1 018 059 |
| 021/123 | Listed Personal Property Losses - Deduct: Total loss ca | AT1 010 025 AT1 010 034 AT1 010 036 AT1 010 038 AT1 021 115 AT1 021 117 AT1 021 119 AT1 021 121 T2 004 961 T2 004 962 T2 004 963 | AT1 021 023 AT1 021 025 | AT1 010 023 AT1 010 025 |
