# T2 rules draft from AuraTax

**Date:** 2026-11-28
**Subject:** A Chapter-3-style rules document for T2, rebuilt from what AuraTax ships. CRA has not published one;
its T2 developer specifications are pending.
**Source:** AuraTax 2.3.33 desktop: its T2 form data, calculator formulas and validator checks.
**Status:** first version. It can't be graded the way the AT1 draft was, because there is no T2 Chapter 3 to compare
against; see "How far to trust it".

**Not a primary source.** This is AuraTax's reading of the T2 forms, written in Chapter 3's shape. Nothing here
may be copied into ca-tax, the BE or the FE. A rule here is a pointer to check against the CRA form.

## What it is

There is one page per T2 schedule (`schedules/<code>.md`, index in [`index.md`](index.md)), with one row per
numbered line in AT1 Chapter 3's columns: Line, Name, Type, Length, +/−, M/O/X and Business rule. The business
rule combines three AuraTax sources, and each statement names its source:

- **Formulas** (`Calculate`, `Must equal`, `Total`): from the T2 formula register,
  [`../2026-11-27-t2-calculation-formulas/`](../2026-11-27-t2-calculation-formulas/README.md).
- **Rule flags** (`Rule: …`): from AuraTax's form data ("required when…", "requires schedule…", limits,
  formats, sign handling); see [`../2026-11-27-form-data-cross-check/`](../2026-11-27-form-data-cross-check/README.md).
- **Checks** (`Check (severity): message`): from AuraTax's validators, in [`checks.csv`](checks.csv).
  - Coverage: 405 checks in 101 modules, 487 entries: 47 errors, 35 untyped errors, 373 warnings, 27 info.
  - Each entry has its condition and AuraTax's English message, with the values filled in.
  - An *untyped* result counts as an error by AuraTax's own convention.
  - 5 checks call helpers in another module and are shown verbatim.

## Numbers

| | Lines | With a rule |
|---|---|---|
| All T2 schedules (141) | 6,366 | 2,067 (32%) |
| GIFI and financial statements (100, 101, 125, 140, 141, 150, 151) | 2,183 | 377 (17%) |
| Everything else | 4,183 | 1,690 (40%) |
| Core and basic-CCPC schedules | 1,153 | 572 (50%) |

A line without a rule here is mostly a plain input line, such as a GIFI amount. That isn't certain, though: a
missing rule may be one AuraTax doesn't implement.

## How far to trust it

The same method was graded on AT1, against TRA's real Chapter 3
([`../2026-11-28-at1-rules-draft/`](../2026-11-28-at1-rules-draft/README.md)):

- The draft had a rule for 80% of Chapter 3's lines.
- In a hand-checked sample, 12 of 15 rules agreed in substance.
- It is strongest on calculations, "must equal" links and consistency checks.
- Expect the same here, with the same blind spots:
  - **Mandatory/Optional/Conditional** is almost absent. AuraTax marks very few lines `required`, and CRA's
    mandatory rules for electronic filing aren't in AuraTax's data.
  - **Explanations and legislative references** aren't there; AuraTax has only code and messages.
  - **AuraTax's own mistakes and gaps** come across unchanged. Examples: its TODO notes in the formula register,
    and the AT1 Schedule 20 line 070 inconsistency.

## How to use it

- **As a working checklist** while building T2 schedules in ca-tax: what each line computes, what it must equal,
  and what AuraTax checks.
- **As a cross-check** against ca-tax. Where they differ, the CRA form or guide decides.
- **When CRA's T2 specifications arrive,** they replace this. Compare them with this draft to see what AuraTax got
  right.

## Contents

| Path | What |
|---|---|
| `index.md` | Schedules, with counts |
| `schedules/<code>.md` | The draft, one page per T2 schedule |
| `draft.csv` | Every line in one file |
| `checks.csv` | Every AuraTax T2 check, with condition, severity and message |

## Regenerating

From the KB root, with AuraTax installed and `npm install` run once in
`validation/auratax/2026-11-27-t2-calculation-formulas/tools/`:

```bash
A=validation/auratax
D=$A/2026-11-28-t2-rules-draft
mkdir -p tmp-t2v
node $A/2026-11-27-t2-calculation-formulas/tools/formulas.mjs --program t2 --validators --out tmp-t2v
cp tmp-t2v/validators.csv $D/checks.csv && rm -r tmp-t2v
python -I $A/2026-11-28-at1-rules-draft/tools/draft.py --program T2 \
  --lines $A/2026-11-27-form-data-cross-check/t2/lines.csv \
  --formulas $A/2026-11-27-t2-calculation-formulas/formulas.csv --validators $D/checks.csv --out $D
```
