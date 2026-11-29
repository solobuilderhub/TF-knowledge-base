"""AuraTax's formula for each line against what the CRA form says about the same line.

    python tools/cross-check-cra.py         -> cra-cross-check.md, cra-cross-check.csv

For every line AuraTax sets with a formula, and for which the CRA fillable form
describes the box (`sources/cra-forms/extracted/<category>/<form>.fields.tsv`,
the screen-reader text CRA writes for each box), compare the lines and lettered
amounts the two name:

  agree        the same references
  differ       both name references, and not the same ones
  cra-silent   AuraTax has a formula and the CRA description states none
               (most input boxes, and every grid cell CRA left undescribed)

Only references on the same schedule are compared ("line 260", "amount 1D");
"Sch 125 line 9999" in AuraTax and "line 9999 of Schedule 125" in CRA's text
are cross-schedule and listed, not compared.

A "differ" is a reason to read the CRA page. It is never, on its own, a reason
to change ca-tax: AuraTax is not a primary source (see ../README.md).

Standard library only.
"""

from __future__ import annotations

import csv
import re
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
REGISTER = HERE.parent / "formulas.csv"
RESEARCH = HERE.parents[3]
EXTRACTED = RESEARCH / "sources" / "cra-forms" / "extracted"
OUT_MD = HERE.parent / "cra-cross-check.md"
OUT_CSV = HERE.parent / "cra-cross-check.csv"

# AuraTax's own working amounts carry a bracketed id: "amount 1D [a1_4]".
AURA_AMOUNT = re.compile(r"\bamount\s+([0-9]{0,2}[A-Z]{1,2}[0-9]?)\s*\[", re.I)
AURA_LINE = re.compile(r"(?<!Sch \d{3} )(?<!Sch \d{3}_PROV )\bline (\d{3,4})\b")
AURA_CROSS = re.compile(r"Sch (\d{3}[A-Z_]*)(?: \([^)]*\))? line (\d{3,4})")
CRA_LINE = re.compile(r"\blines? (\d{3,4})\b(?! (?:of|on|in) (?:the )?(?:T2 return|Schedule|Form))", re.I)
CRA_AMOUNT = re.compile(r"\bamounts? ([0-9]{0,2}[A-Z]{1,2}[0-9]?)\b", re.I)
# "Amount 3D minus 3E": a second letter after an operator, with the word "amount" left out.
CRA_BARE = re.compile(r"\b(?:minus|plus|or|and)\s+([0-9]{1,2}[A-Z])\b")
# A sentence that says where the figure goes is a carry, not an input to it.
CRA_DESTINATION = re.compile(r"(?:^|(?<=\.))\s*(?:Enter|Include)\b[^.]*\b(?:on|at|in)\b[^.]*(?:\.|$)")
CRA_CROSS = re.compile(r"\bline (\d{3,4}) (?:of|on|in) (?:the )?(T2 return|Schedule \d+|Form T\d+)")
STATES = re.compile(r"\b(plus|minus|multiplied|divided|whichever|greater of|total of|add lines|subtotal)\b", re.I)


def form_file(schedule: str) -> Path | None:
    stem = "T2-jacket" if schedule == "200" else f"T2SCH{int(schedule):02d}-" if schedule.isdigit() else None
    if stem is None:
        return None
    for p in EXTRACTED.rglob("*.fields.tsv"):
        if p.name.startswith(stem):
            return p
    return None


def cra_descriptions(path: Path) -> dict[str, str]:
    out: dict[str, str] = {}
    with path.open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            line = r["line"]
            if line and line not in out:
                out[line] = re.sub(r"^\s*Line\s+\d+\.?\s*", "", r["speak"]).strip()
    return out


# "lines 220, 230, and 240", "amounts 2A, 2B, 2C, and 2D", "Amount A, B, C, or K",
# "columns 3N, 3O, and 3P", "lines 350 to 370". Letters are upper case, so the
# prose "amount in brackets" or "amount on line" is never read as a letter.
ITEM = r"(?:\d{3,4}|[0-9]{0,2}[A-Z]{1,2}[0-9]?)"
LIST = re.compile(
    r"\b(?i:(lines?|amounts?|columns?))\s+(" + ITEM + r"(?:\s+to\s+" + ITEM + r"|(?:,\s*(?:(?i:and|or)\s+)?|\s+(?i:and|or)\s+)" + ITEM + r")*)\b"
)


def refs_cra(text: str, own_line: str, form_lines: list[str]) -> set[str]:
    # The box's own caption comes first ("Amount 1D. Total ..."): the letter it
    # opens with names the box itself, not something it reads.
    text = re.sub(r"^\s*(?:Amount|Column) [0-9]{0,2}[A-Z]{1,2}[0-9]?\.\s*", "", text)
    text = CRA_DESTINATION.sub(" ", text)
    # Anything named with another form is a cross-schedule reference.
    text = re.sub(r"\b(?:lines?|amounts?) [^.]*?\b(?:of|on) (?:the )?(?:T2 return|Schedule \d+|Form T\d+)", " ", text, flags=re.I)
    out: set[str] = set()
    for kind, body in LIST.findall(text):
        rng = re.fullmatch(r"(\d{3,4})\s+to\s+(\d{3,4})", body)
        if rng:
            lo, hi = int(rng.group(1)), int(rng.group(2))
            out |= {f"line {l}" for l in form_lines if lo <= int(l) <= hi}
            continue
        for item in re.split(r",\s*(?:(?i:and|or)\s+)?|\s+(?i:and|or)\s+", body):
            item = item.strip()
            if re.fullmatch(r"\d{3,4}", item):
                out.add(f"line {item}")
            elif re.fullmatch(r"[0-9]{0,2}[A-Z]{1,2}[0-9]?", item):
                out.add(f"amount {item}")
    out |= {f"amount {m}" for m in CRA_BARE.findall(text)}
    out.discard(f"line {own_line}")
    return out


def refs_aura(formula: str, own_line: str) -> set[str]:
    stripped = AURA_CROSS.sub("", formula)
    lines = {f"line {m}" for m in AURA_LINE.findall(stripped) if m != own_line}
    amounts = {f"amount {m.upper()}" for m in AURA_AMOUNT.findall(formula)}
    return lines | amounts


def main() -> int:
    with REGISTER.open(encoding="utf-8-sig", newline="") as f:
        register = list(csv.DictReader(f))
    by_line: dict[tuple[str, str], list[dict]] = defaultdict(list)
    for r in register:
        if r["kind"] not in ("set", "total (total index)", "total recomputed"):
            continue
        if not re.fullmatch(r"\d{3,4}", r["line"]) or not r["schedule"].isdigit():
            continue
        by_line[(r["schedule"], r["line"])].append(r)

    descriptions: dict[str, dict[str, str]] = {}
    rows = []
    for (schedule, line), entries in sorted(by_line.items(), key=lambda kv: (int(kv[0][0]), int(kv[0][1]))):
        if schedule not in descriptions:
            path = form_file(schedule)
            descriptions[schedule] = cra_descriptions(path) if path else {}
        text = descriptions[schedule].get(line)
        if text is None:
            continue
        aura = set()
        for e in entries:
            aura |= refs_aura(e["formula"], line)
        cra = refs_cra(text, line, list(descriptions[schedule]))
        if not STATES.search(text) or not cra:
            verdict = "cra-silent"
        elif aura == cra:
            verdict = "agree"
        else:
            verdict = "differ"
        rows.append(
            {
                "schedule": schedule,
                "line": line,
                "verdict": verdict,
                "cra": "; ".join(sorted(cra)),
                "auratax": "; ".join(sorted(aura)),
                "cra_text": text,
                "auratax_formula": " || ".join(e["formula"] for e in entries),
            }
        )

    with OUT_CSV.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    counts: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))
    for r in rows:
        counts[r["schedule"]][r["verdict"]] += 1
    md = [
        "# AuraTax formulas against the CRA forms",
        "",
        "Generated by `tools/cross-check-cra.py`. Do not edit by hand.",
        "",
        "For each line AuraTax sets with a formula, the lines and lettered amounts it reads, against the ones",
        "CRA's own description of the box names (the fillable form's field list). A *differ* is a reason to read",
        "the CRA page, never on its own a reason to change ca-tax.",
        "",
        "| Schedule | agree | differ | CRA states no arithmetic |",
        "|---|---|---|---|",
    ]
    for s in sorted(counts, key=int):
        c = counts[s]
        md.append(f"| {s} | {c['agree']} | {c['differ']} | {c['cra-silent']} |")
    total = defaultdict(int)
    for c in counts.values():
        for k, v in c.items():
            total[k] += v
    md.append(f"| **all** | **{total['agree']}** | **{total['differ']}** | **{total['cra-silent']}** |")
    md += ["", "## Differ", "", "| Sch | Line | CRA names | AuraTax reads | CRA says |", "|---|---|---|---|---|"]
    for r in rows:
        if r["verdict"] == "differ":
            md.append(
                f"| {r['schedule']} | {r['line']} | {r['cra']} | {r['auratax']} | {r['cra_text'][:160].replace('|', '/')} |"
            )
    OUT_MD.write_text("\n".join(md) + "\n", encoding="utf-8", newline="\n")
    print(f"{len(rows)} lines compared: {dict(total)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
