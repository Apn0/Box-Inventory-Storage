#!/usr/bin/env python3
"""Het plan als gekleurde PDF met de stand van nu: overzicht, containers, haallijst.

    python tools/plan_pdf.py plan.pdf             # stand uit de live sheet
    python tools/plan_pdf.py plan.pdf --offline   # stand uit de spiegels in data/

Bladzijde 1 is de hele kast (elke rij van 10 met haar categorie), daarna een
bladzijde per container, daarna per oude doos wat er nog uit moet. Leest alleen,
schrijft niets naar de sheet. Heeft `reportlab` nodig, dat staat niet in
requirements.txt.

De stand per onderdeel komt uit de sheet, met twee dingen die de sheet niet kan
weten en die daarom in het plan staan: `fromLabelled` (het ligt al in een doos met
een nieuw etiket en moet nog een keer) en `seen` (Arno zag het in de nieuwe doos,
terwijl zijn oude doos hetzelfde nummer had).
"""
from __future__ import annotations

import argparse
import datetime
import pathlib
import sys

from reportlab.lib.colors import Color, HexColor, white
from reportlab.lib.pagesizes import A4, landscape
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import place  # noqa: E402
from inventory_core.resolver import CONTAINER_SIZE, build_items  # noqa: E402
from utils import slug  # noqa: E402

NAME = {"mcu": "Boards", "sensor": "Sensors", "interface": "Interface", "driver": "Drivers",
        "power": "Power", "motor": "Motors", "display": "LEDs + displays",
        "comms": "Wireless + optical", "switch": "Switches + controls",
        "connector": "Connectors + cable", "mechanical": "Mechanical", "fastener": "Fasteners",
        "material": "Raw material", "tool": "Tools"}
# One hue per row of categories; two related categories share it, 0 = deeper, 1 = lighter.
FAMILY = {"mcu": ("#2a78d6", 0), "sensor": ("#2a78d6", 1),
          "interface": ("#eb6834", 0), "driver": ("#eb6834", 1),
          "power": ("#1baf7a", 0), "motor": ("#eda100", 0),
          "display": ("#e87ba4", 0), "comms": ("#e87ba4", 1),
          "switch": ("#008300", 0), "connector": ("#008300", 1),
          "mechanical": ("#6250d6", 0), "fastener": ("#6250d6", 1),
          "material": ("#e34948", 0), "tool": ("#e34948", 1)}
INK, INK2, MUTE, LINE = (HexColor(h) for h in ("#0b0b0b", "#52514e", "#8a8984", "#d9d8d3"))
STATES = (("placed", "placed"), ("todo", "still to carry"),
          ("again", "placed, must move once more"),
          ("check", "same old and new number: check it is in the new box"))
W, H = landscape(A4)
MX, GAP, ROW = 26, 3, 10
BW = (W - 2 * MX - (ROW - 1) * GAP) / ROW


def fonts() -> None:
    """Segoe UI has the ≥, × and Ω the part names use; Helvetica is the fallback."""
    for alias, file, fallback in (("R", "segoeui.ttf", "Helvetica"), ("B", "segoeuib.ttf", "Helvetica-Bold")):
        path = pathlib.Path(r"C:\Windows\Fonts") / file
        pdfmetrics.registerFont(TTFont(alias, str(path)) if path.exists()
                                else pdfmetrics.Font(alias, fallback, "WinAnsiEncoding"))


# --------------------------------------------------------------------- data
def state(part: dict, box: int, here: dict | None, there: dict | None) -> str:
    """Where one part of the plan is now; 'gone' = the sheet has it in neither box."""
    if part["oldBox"] == box:
        return "gone" if not there else "placed" if part.get("seen") else "check"
    if here:
        return "again" if part.get("fromLabelled") else "todo"
    return "placed" if there else "gone"


def contents(plan: dict, active: list[dict]) -> dict[int, dict]:
    """box -> {cat, label, parts} at the end state: the plan's parts plus what was
    filed in a box and is not in the plan. A part the sheet no longer has is left out."""
    live = {(slug(i["name"]), i["box"]): i for i in active}
    cat = {n: b["category"] for b in plan["blocks"] for n in range(b["from"], b["to"] + 1)}
    planned, out = set(), {}
    for nb, b in plan["boxes"].items():
        box = int(nb)
        for p in b["parts"]:
            k = slug(p["name"])
            planned |= {(k, p["oldBox"]), (k, box)}
            here, there = live.get((k, p["oldBox"])), live.get((k, box))
            st = state(p, box, here, there)
            if st == "gone":
                continue
            found = there if st in ("placed", "check") else here
            out.setdefault(box, []).append({
                "name": p["name"], "old": p["oldBox"], "state": st,
                "qty": "pile" if found["countType"] == "bulk" else found["qty"]})
    for i in active:
        if i["box"] in cat and (slug(i["name"]), i["box"]) not in planned:
            out.setdefault(i["box"], []).append({
                "name": i["name"], "old": None, "state": "placed",
                "qty": "pile" if i["countType"] == "bulk" else i["qty"]})
    return {n: {"cat": cat[n], "parts": ps,
                "label": plan["boxes"].get(str(n), {}).get("label") or ps[0]["name"]}
            for n, ps in sorted(out.items())}


# ------------------------------------------------------------------ drawing
def mix(hexa: str, share: float) -> Color:
    h = HexColor(hexa)
    return Color(1 - (1 - h.red) * share, 1 - (1 - h.green) * share, 1 - (1 - h.blue) * share)


def body(cat: str) -> Color:
    hue, step = FAMILY[cat]
    return mix(hue, (0.36, 0.17)[step])


def strip(cat: str) -> Color:
    hue, step = FAMILY[cat]
    return mix(hue, (1.0, 0.62)[step])


def wrap(text: str, font: str, size: float, width: float) -> list[str]:
    out, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if stringWidth(trial, font, size) <= width:
            cur = trial
            continue
        if cur:
            out.append(cur)
        while stringWidth(word, font, size) > width:
            k = len(word)
            while k > 1 and stringWidth(word[:k], font, size) > width:
                k -= 1
            out.append(word[:k])
            word = word[k:]
        cur = word
    return out + [cur] if cur else out


def fit(text: str, font: str, size: float, width: float) -> str:
    if stringWidth(text, font, size) <= width:
        return text
    while text and stringWidth(text + "…", font, size) > width:
        text = text[:-1]
    return text.rstrip() + "…"


def amount(p: dict) -> str:
    return " pile" if p["qty"] == "pile" else f" ×{p['qty']}"


class Pages:
    def __init__(self, path: pathlib.Path, plan: dict, boxes: dict[int, dict], stamp: str):
        self.c = canvas.Canvas(str(path), pagesize=(W, H))
        self.c.setTitle(f"Smart box plan {plan['generated']}")
        self.plan, self.boxes, self.stamp = plan, boxes, stamp
        self.cat = {n: b["category"] for b in plan["blocks"] for n in range(b["from"], b["to"] + 1)}
        self.last = -(-max(self.cat) // CONTAINER_SIZE) * CONTAINER_SIZE
        self.overflow: list[int] = []

    def text(self, x, y, s, font="R", size=8.0, color=INK):
        self.c.setFillColor(color)
        self.c.setFont(font, size)
        self.c.drawString(x, y, s)

    def title(self, head, sub):
        self.text(MX, H - 36, head, "B", 16)
        self.text(MX, H - 49, sub, "R", 8.5, INK2)

    def dot(self, x, y, st, r=1.9):
        c = self.c
        c.setLineWidth(0.8)
        c.setStrokeColor(INK)
        c.setFillColor(INK if st == "placed" else white)
        c.circle(x, y, r, 1, 1)
        if st == "again":
            c.line(x - r - 1, y - r - 1, x + r + 1, y + r + 1)
        elif st == "check":
            c.setFillColor(INK)
            half = c.beginPath()
            half.arc(x - r, y - r, x + r, y + r, 90, 180)
            half.close()
            c.drawPath(half, 0, 1)

    def key(self, y, extra=""):
        x = MX
        for st, words in STATES:
            self.dot(x, y + 2.5, st)
            self.text(x + 6, y, words, "R", 7.5, INK2)
            x += 16 + stringWidth(words, "R", 7.5)
        self.text(x + 4, y, extra, "R", 7.5, INK2)

    def band(self, y, lo, hi, size):
        """The category names over one row, each with a strip in its colour."""
        for b in self.plan["blocks"]:
            a, z = max(lo, b["from"]), min(hi, b["to"])
            if a > z:
                continue
            x0 = MX + (a - lo) * (BW + GAP)
            x1 = MX + (z - lo) * (BW + GAP) + BW
            self.c.setFillColor(strip(b["category"]))
            self.c.rect(x0, y, x1 - x0, 2.2, 0, 1)
            self.text(x0, y + 4, fit(NAME[b["category"]], "B", size, x1 - x0), "B", size)

    def cell(self, x, y, w, h, n):
        b = self.boxes.get(n)
        if b:
            self.c.setFillColor(body(b["cat"]))
            self.c.rect(x, y, w, h, 0, 1)
        else:
            self.c.setFillColor(white)
            self.c.setStrokeColor(LINE)
            self.c.setLineWidth(0.5)
            self.c.rect(x + .25, y + .25, w - .5, h - .5, 1, 1)
        return b

    def overview(self):
        self.title(f"Smart box: the plan of {self.plan['generated']}",
                   "Every row of 10 holds one category, or two related ones. Two related categories share "
                   f"a colour, deeper and lighter. Dots: what the sheet says on {self.stamp}.")
        y, bh = H - 62, 19.5
        for lo0 in range(1, self.last + 1, CONTAINER_SIZE):
            top = max((n for n in self.cat if lo0 <= n < lo0 + CONTAINER_SIZE), default=lo0)
            free = f"   ({top + 1}–{lo0 + CONTAINER_SIZE - 1} free)" if top < lo0 + CONTAINER_SIZE - 1 else ""
            self.text(MX, y - 7, f"Container {(lo0 - 1) // CONTAINER_SIZE + 1}   boxes "
                                 f"{lo0}–{lo0 + CONTAINER_SIZE - 1}{free}", "B", 8, INK2)
            y -= 10
            for lo in range(lo0, top + 1, ROW):
                y -= 12
                self.band(y, lo, lo + ROW - 1, 7.2)
                y -= bh + 0.6
                for n in range(lo, lo + ROW):
                    x = MX + (n - lo) * (BW + GAP)
                    b = self.cell(x, y, BW, bh, n)
                    ink = INK if b else MUTE
                    self.text(x + 3, y + bh - 8, str(n), "B", 7.2, ink)
                    nx = x + 5.5 + stringWidth(str(n), "B", 7.2)
                    self.text(nx, y + bh - 8, fit(b["label"] if b else "free", "R", 6.9, x + BW - 2 - nx), "R", 6.9, ink)
                    for j, p in enumerate(b["parts"] if b else []):
                        self.dot(x + 5.5 + j * 6.4, y + 5, p["state"])
                y -= 2
            y -= 2.5
        self.key(14, "one dot per part")
        self.c.showPage()

    def container(self, lo0):
        self.title(f"Container {(lo0 - 1) // CONTAINER_SIZE + 1}: boxes {lo0}–{lo0 + CONTAINER_SIZE - 1}",
                   "“old 14” = take it from the old handwritten box 14.")
        rows = CONTAINER_SIZE // ROW
        y = H - 60
        rh = (y - 26) / rows
        for r in range(rows):
            lo = lo0 + r * ROW
            by = y - 14
            self.band(by, lo, lo + ROW - 1, 8.5)
            bh = rh - 22
            for n in range(lo, lo + ROW):
                self.box(MX + (n - lo) * (BW + GAP), by - bh - 1, bh, n)
            y -= rh
        self.key(12)
        self.c.showPage()

    def box(self, x, y, bh, n):
        b = self.cell(x, y, BW, bh, n)
        self.text(x + 4, y + bh - 14, str(n), "B", 12, INK if b else MUTE)
        if not b:
            self.text(x + 4, y + bh - 25, "free", "R", 7.5, MUTE)
            return
        ty = y + bh - 26
        for ln in wrap(b["label"], "B", 8.4, BW - 8)[:3]:
            self.text(x + 4, ty, ln, "B", 8.4)
            ty -= 9.6
        size = 8.0
        while size > 4.8:
            need = sum((len(wrap(p["name"] + amount(p), "R", size, BW - 14)) + (p["state"] != "placed"))
                       * (size + 1.1) + 2.2 for p in b["parts"])
            if need <= ty - y + 2:
                break
            size -= 0.2
        if size <= 4.8:
            self.overflow.append(n)
        ty -= 1
        for p in b["parts"]:
            self.dot(x + 6.5, ty + size * 0.32, p["state"], 1.7)
            for ln in wrap(p["name"] + amount(p), "R", size, BW - 14):
                self.text(x + 11, ty, ln, "R", size)
                ty -= size + 1.1
            if p["state"] != "placed":
                where = f"now in {p['old']}" if p["state"] == "again" else f"old {p['old']}"
                self.text(x + 11, ty, where, "B", size, INK2)
                ty -= size + 1.1
            ty -= 2.2

    def pick_list(self):
        """Per old box what still has to come out, three columns. What already lies
        in a labelled box and moves again comes first: it is not in an old box."""
        todo = [(p, n) for n, b in self.boxes.items() for p in b["parts"] if p["state"] != "placed"]
        groups: dict[tuple, list] = {}
        for p, n in sorted(todo, key=lambda t: (t[0]["state"] != "again", t[0]["old"], t[1])):
            groups.setdefault((p["state"] != "again", p["old"]), []).append((p, n))
        colw, gap, size, lead = (W - 2 * MX - 2 * 18) / 3, 18, 8.0, 10.4
        col, y, same = 0, 0.0, False
        head = f"Pick list: {len(todo)} parts to carry or check"

        def page():
            nonlocal col, y
            self.title(head, "Empty one old box at a time. Left the old box, right the new box. "
                             f"What the sheet already has in its new box on {self.stamp} is left out.")
            col, y = 0, H - 66

        def close():
            nonlocal same
            if same:
                self.text(MX, 12, "same = the old and the new box have the same number, so the app shows it as done: "
                                  "look whether it is in the new box.", "R", 7.5, INK2)
            same = False
            self.c.showPage()

        page()
        for (is_old, old), rows in groups.items():
            lines = [wrap(p["name"] + amount(p), "R", size, colw - 78) for p, _ in rows]
            high = sum(max(1, len(ls)) * lead + 2.4 for ls in lines) + 15 + (0 if is_old else 12)
            if y - high < 24:
                col += 1
                y = H - 66
                if col == 3:
                    close()
                    page()
            x = MX + col * (colw + gap)
            if not is_old:
                self.text(x, y - 6, f"First, from the labelled box {old}:", "B", size, INK2)
                y -= 12
            self.c.setStrokeColor(LINE)
            self.c.setLineWidth(0.6)
            self.c.line(x, y, x + colw, y)
            y -= 10
            self.text(x, y, str(old), "B", 11)
            for (p, n), ls in zip(rows, lines):
                self.c.setStrokeColor(INK2)
                self.c.setLineWidth(0.7)
                self.c.setFillColor(white)
                self.c.rect(x + 25, y - 1, 7, 7, 1, 1)
                for k, ln in enumerate(ls):
                    self.text(x + 37, y - k * lead, ln, "R", size)
                if p["state"] == "check":
                    self.text(x + colw - 41, y, "same", "R", 6.2, MUTE)
                    same = True
                self.c.setFillColor(body(self.cat[n]))
                self.c.rect(x + colw - 23, y - 2.6, 23, 10.6, 0, 1)
                self.c.setFillColor(INK)
                self.c.setFont("B", 8.6)
                self.c.drawCentredString(x + colw - 11.5, y, str(n))
                y -= max(1, len(ls)) * lead + 2.4
            y += 5
        close()

    def save(self):
        self.overview()
        for lo0 in range(1, self.last + 1, CONTAINER_SIZE):
            self.container(lo0)
        self.pick_list()
        self.c.save()


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("out", type=pathlib.Path)
    ap.add_argument("--offline", action="store_true", help="use data/*.csv mirrors, not the live sheet")
    args = ap.parse_args(argv)
    fonts()
    plan = place.load_plan()
    rows, meta = place.load_rows(args.offline)
    active = [i for i in build_items(rows) if i["status"] == "active"]
    now = datetime.datetime.now()
    stamp = f"{now.day} {now:%b %Y, %H:%M}" if not args.offline else "the offline mirrors in data/"
    boxes = contents(plan, active)
    pages = Pages(args.out, plan, boxes, stamp)
    pages.save()
    states = [p["state"] for b in boxes.values() for p in b["parts"]]
    print(f"{meta['source']}\nwrote {args.out}  " + ", ".join(f"{states.count(s)} {s}" for s, _ in STATES)
          + (f"  | text did not fit in boxes {pages.overflow}" if pages.overflow else ""))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
