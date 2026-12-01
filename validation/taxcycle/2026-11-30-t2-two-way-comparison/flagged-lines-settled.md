# The three flagged T2 lines, read on the CRA forms

**Date:** 2026-12-01. Settles the three "check on the CRA form" lines of [`README.md`](README.md). Sources: the PDFs under
`sources/cra-forms/pdf/`.

| Line | What the form prints | Products |
|---|---|---|
| Sch 33 line 690 | Resident corporation: line 500 × line 610 ÷ taxable income (nil taxable income is deemed $1,000). Line 790 has the same title and is the non-resident calculation. | Each names one factor; both are part of it. |
| T2 line 760 | Schedule 5: "If the amount on line 255 is positive, enter … on line 760 of the T2 return. If … negative, … on line 812." | TaxCycle's 005/255. |
| Sch 311 line 120 | Note 2: $1 million × the percentage in column 3 (110), or nil (total of column 3 over 100%, or associated with no agreement filed). | AuraTax's 110; the $1 million is a constant. |

Reading them found that ca-tax filed a resident's Schedule 33 figure on 790 instead of 690; fixed there.
