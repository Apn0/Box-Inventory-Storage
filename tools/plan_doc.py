#!/usr/bin/env python3
"""Het plan als leesbaar document: data/reorg_plan.json -> data/REORG_PLAN.md.

    python tools/plan_doc.py

Pas REORG_PLAN.md niet met de hand aan: tests/test_reorg_plan.py eist dat het
gelijk is aan wat dit script van het plan maakt. Wat al verhuisd is staat er niet
in, dat weet alleen de sheet (Walk the shelf, of tools/place.py --status).
De gekleurde print-versie met de stand van nu: tools/plan_pdf.py.
"""
from __future__ import annotations

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from inventory_core.resolver import CATEGORY_LABELS, CONTAINER_SIZE  # noqa: E402

PLAN = ROOT / "data" / "reorg_plan.json"
DOC = ROOT / "data" / "REORG_PLAN.md"


def span(lo: int, hi: int) -> str:
    return str(lo) if lo == hi else f"{lo}–{hi}"


def spans(numbers: list[int]) -> str:
    """[83, 84, 85, 86, 90] -> '83–86, 90'."""
    runs: list[list[int]] = []
    for n in numbers:
        if runs and runs[-1][1] == n - 1:
            runs[-1][1] = n
        else:
            runs.append([n, n])
    return ", ".join(span(lo, hi) for lo, hi in runs) or "geen"


def label(cat: str) -> str:
    return CATEGORY_LABELS.get(cat, cat)


def qty(p: dict) -> str:
    return str(p["qty"]) if p["countType"] == "exact" else "hoop"


def old(p: dict) -> str:
    """A part that already lies in a labelled box and moves once more says so."""
    return f"{p['oldBox']} (nieuwe doos)" if p.get("fromLabelled") else str(p["oldBox"])


def render(plan: dict) -> str:
    row, boxes = plan["rules"]["row"], {int(n): b for n, b in plan["boxes"].items()}
    parts = [(n, p) for n, b in sorted(boxes.items()) for p in b["parts"]]
    last = max(b["to"] for b in plan["blocks"])
    room = -(-last // CONTAINER_SIZE) * CONTAINER_SIZE
    out: list[str] = []
    A = out.append

    A("# Nieuwe indeling elektronica — werkblad")
    A("")
    A(f"Plan van {plan['generated']}, uit `data/reorg_plan.json` gemaakt met `tools/plan_doc.py`. "
      f"{len(parts)} onderdelen, {len(boxes)} dozen, nummers 1–{last} "
      f"({room // CONTAINER_SIZE} containers van {CONTAINER_SIZE}; {span(last + 1, room)} is vrij). "
      f"De 400-serie blijft ongemoeid.")
    A("")
    A(f"Regels: één categorie per rij van {row}, of twee verwante; soortgelijke onderdelen bij elkaar; "
      f"max {plan['rules']['perBox']} onderdelen per doos; een losse hoop krijgt een eigen doos. "
      f"Een oud doosnummer is niet hetzelfde als het nieuwe doosnummer.")
    A("")
    A("## Overzicht per rij")
    A("")
    A("| Container | Dozen | Categorie |")
    A("|---|---|---|")
    for lo in range(1, last + 1, row):
        hi = lo + row - 1
        cats = [f"{label(b['category'])} ({span(max(lo, b['from']), min(hi, b['to']))})"
                for b in plan["blocks"] if b["from"] <= hi and b["to"] >= lo]
        A(f"| {(lo - 1) // CONTAINER_SIZE + 1} | {span(lo, hi)} | {' + '.join(cats)} |")
    A("")
    A("## Overzicht per categorie")
    A("")
    A("| Categorie | Nummers | Gevulde dozen | Vrije nummers |")
    A("|---|---|---|---|")
    for b in plan["blocks"]:
        numbers = range(b["from"], b["to"] + 1)
        A(f"| {label(b['category'])} | {span(b['from'], b['to'])} | {sum(n in boxes for n in numbers)} "
          f"| {spans([n for n in numbers if n not in boxes])} |")
    A("")
    A("## Wat komt er in welke nieuwe doos")
    for lo in range(1, last + 1, CONTAINER_SIZE):
        hi = lo + CONTAINER_SIZE - 1
        A("")
        A(f"### Container {(lo - 1) // CONTAINER_SIZE + 1} (dozen {span(lo, hi)})")
        A("")
        A("| Nieuwe doos | Etiket | Categorie | Onderdeel | Aantal | Oude doos |")
        A("|---|---|---|---|---|---|")
        for n in range(lo, hi + 1):
            if n not in boxes:
                continue
            head = f"| {n} | {boxes[n]['label']} | {label(boxes[n]['category'])} "
            if not boxes[n]["parts"]:
                A(head + "| ligt er al, niets te verhuizen | | |")
            for k, p in enumerate(boxes[n]["parts"]):
                A((head if k == 0 else "| | | ") + f"| {p['name']} | {qty(p)} | {old(p)} |")
    A("")
    A("## Leegruimvolgorde — per oude doos")
    A("")
    A("Werk oude doos voor oude doos; elke regel zegt waar het onderdeel heen gaat.")
    A("")
    A("| Oude doos | Onderdeel | Naar nieuwe doos |")
    A("|---|---|---|")
    for n, p in sorted(parts, key=lambda t: (t[1]["oldBox"], bool(t[1].get("fromLabelled")), t[0])):
        A(f"| {old(p)} | {p['name']} | **{n}** |")
    return "\n".join(out) + "\n"


def main() -> int:
    text = render(json.loads(PLAN.read_text(encoding="utf-8")))
    DOC.write_text(text, encoding="utf-8")
    print(f"wrote {DOC}  ({text.count(chr(10))} lines)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
