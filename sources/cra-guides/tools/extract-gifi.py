"""CRA guide RC4088 -> the GIFI code index: ../RC4088-gifi.html -> ../extracted/gifi-codes.tsv

The HTML edition of the guide, not the PDF: the PDF prints Appendix A in two
columns beside running prose, and a text reading interleaves the two. The HTML
keeps each code in its own table row.

Appendix A has one table per part of the statements ("GIFI codes for current
assets", ...). In each row the first cell is the code and the second its name,
then any description. A code in bold is a summary item: it is used either on
its own or replaced by the detail items printed under it (the guide says so for
the GIFI-Short: "Include all amounts here that would have otherwise been
reported under items 2181 to 2183"). A code not in bold is a detail item.

One row per code per table:

    code  name  table  level  parent  note

  table   the table's caption, e.g. "GIFI codes for current assets"
  level   summary (bold) or detail
  parent  for a detail item, the summary item printed above it in the same
          table, when there is one
  note    the rest of the description, whitespace collapsed

A code printed in two tables (3540 to 3580 appear under both equity and
partners' capital) has a row in each.

Standard library only.

    python extract-gifi.py
"""

from __future__ import annotations

import csv
import html
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "RC4088-gifi.html"
OUT = HERE.parent / "extracted" / "gifi-codes.tsv"


def text(fragment: str) -> str:
    fragment = re.sub(r"<br\s*/?>|</p>", "\n", fragment)
    return html.unescape(re.sub(r"<[^>]+>", "", fragment)).replace("\xa0", " ")


def main() -> int:
    if not SOURCE.exists():
        print(f"not found: {SOURCE}", file=sys.stderr)
        return 1
    page = SOURCE.read_text(encoding="utf-8")
    rows_out = []
    for table in re.findall(r"<table.*?</table>", page, re.S):
        cap = re.search(r"<caption.*?>(.*?)</caption>", table, re.S)
        caption = " ".join(text(cap.group(1)).split()) if cap else ""
        if not caption.startswith("GIFI codes for"):
            continue
        parent = ""
        for row in re.findall(r"<tr.*?</tr>", table, re.S):
            cells = re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", row, re.S)
            if len(cells) < 2:
                continue
            code_cell = cells[0]
            code = re.sub(r"\D", "", text(code_cell))
            if not re.fullmatch(r"\d{4}", code):
                continue
            summary = "<b>" in code_cell or "<strong>" in code_cell
            lines = [" ".join(x.split()) for x in text(cells[1]).split("\n")]
            lines = [x for x in lines if x]
            name = lines[0] if lines else ""
            note = " ".join(lines[1:])
            if summary:
                parent = code
            rows_out.append(
                (code, name, caption, "summary" if summary else "detail", "" if summary else parent, note)
            )
    OUT.parent.mkdir(exist_ok=True)
    with OUT.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["code", "name", "table", "level", "parent", "note"])
        w.writerows(rows_out)
    codes = {r[0] for r in rows_out}
    tables = {r[2] for r in rows_out}
    print(f"{len(rows_out)} rows, {len(codes)} codes, {len(tables)} tables -> {OUT.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
