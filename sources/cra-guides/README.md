# CRA guides

Guides CRA publishes alongside the forms, held for what the forms themselves do not print.

| File | What | Used for |
|---|---|---|
| `RC4088-gifi.html` | Guide RC4088, General Index of Financial Information, HTML edition (captured 2026-11-29) | The GIFI code index (Appendix A) and the validity rules for Schedules 100 and 125 |
| `RC4088-gifi-23.pdf` | The same guide, PDF edition `rc4088-23e.pdf` | Reference; its two-column layout interleaves the code list with prose, so the HTML is what is extracted |

`extracted/gifi-codes.tsv` comes from the HTML by `tools/extract-gifi.py`: every code, its name, its Appendix A
table, and whether it is a summary item or a detail. The GIFI chart the code uses is in `@classytic/ledger-ca`
(pinned to RC4088 by its own conformance test); this extraction is the independent reading to check it against.

Fetched through a browser session (canada.ca does not answer curl from this machine). Read the page through
`sys.stdin.buffer` and decode as UTF-8: on Windows, plain `sys.stdin` decodes as cp1252 and garbles every dash.
