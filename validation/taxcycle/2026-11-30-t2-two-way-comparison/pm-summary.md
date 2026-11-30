# Tax rules cross-check: AT1 and T2

**Date:** 30 November 2026

## In short

- **Why:** CRA hasn't published a T2 rule book like Alberta's Chapter 3 for AT1. To fill the gap, we took the
  business rules out of two certified tax products, AuraTax and TaxCycle, and compared them.
- **AT1 test:** we first tried the method on AT1, where Chapter 3 tells us the right answers. It worked. Between them,
  the products matched about three out of four of Chapter 3's rules. Where their rules could be compared directly, they
  agreed 89% of the time.
- **T2 result:** where the two products' rules could be compared directly, they agree on 91% of T2 lines. None of
  the differences is a real conflict. Three lines need a check against the CRA form.

## Why we did this

To build the tax engine, we need to know how every line on the form is calculated and checked. For AT1, Alberta gave
us Chapter 3, which spells this out line by line. CRA has no public equivalent for T2; we expect official
specifications later. Until they arrive, two certified products agreeing on a rule is the best evidence we can get.

## What we did

1. We took the calculation rules and checks for every form line out of both products.
2. **AT1:** we compared both products with Chapter 3, to see how far this method can be trusted.
3. **T2:** we compared the two products with each other, line by line.

## AT1 results: a test against the official rule book

| | Result |
|---|---|
| Chapter 3 lines each product covers | AuraTax 96%, TaxCycle 92% |
| Chapter 3 rules matched by at least one product | 74% |
| The two products agree with each other, where their rules can be compared directly | 89% |
| Mandatory lines: TaxCycle marks 154 | 150 match Chapter 3 |

Most misses happened because a product writes a rule using its own internal fields instead of form line numbers. They
are not errors. The check also found one AT1 line (Schedule 20, line 070) where AuraTax contradicts itself.

AT1 itself is already certified. This was only a test of the method.

## T2 results

| | Lines |
|---|---|
| T2 lines checked (present in both products) | 3,544 |
| Lines where both products' rules could be compared directly | 627 |
| — the products agree | **569 (91%)** |
| — the products differ | 58 (9%): none is a real conflict, and 3 need a check on the CRA form |

The other lines couldn't be compared directly, for two reasons:

- On most of them, only one product or neither has a rule. These are often plain input lines, such as names and
  amounts typed in.
- On the rest, a product writes its rule using its own internal fields instead of form line numbers.

**Not covered:** the financial statement schedules (GIFI), the SR&ED form (T661) and the insurance-company schedules.
Only AuraTax has those, so nothing confirms them.

## Already useful

Comparing AuraTax's form data with ours found errors in our own T2 form setup, on Schedules 21, 23, 31 and 130. Each
was confirmed on the CRA form and passed to Sadman to fix.

## What this means

- The 569 lines where both products agree give the team a reliable checklist while the T2 forms are built. Each rule is
  still confirmed against the CRA form before it goes into our engine.
- Lines where only one product has a rule are leads to check, not proof.
- The other products are only a cross-check. None of their code or material goes into our product, and the CRA form
  stays the authority.
- When CRA's official T2 specifications arrive, they replace this work.

## Next steps

1. Check the 3 flagged T2 lines against the CRA form.
2. Use the agreeing rules as a checklist when reviewing the T2 forms Sadman is building.
3. Switch to CRA's specifications when they arrive.
