"""data/reorg_plan.json: the layout Arno approved on 2026-12-01.

What he asked for is pinned here, so an edit of the plan cannot quietly undo it:
one category per row of 10 (or two related ones), at most three parts per box, a
pile alone in its box. Plus what would make the app or the paper lie: a part sent
to the box with its own old number (the sheet cannot tell old 36 from new 36, so
it reads as moved at once), two parts the log takes for one, and a REORG_PLAN.md
that no longer says what the plan says.
"""
import importlib.util
import json
import pathlib

import pytest

from inventory_core.resolver import CATEGORY_LABELS, CONTAINER_SIZE
from utils import slug

ROOT = pathlib.Path(__file__).resolve().parent.parent
PLAN = json.loads((ROOT / "data" / "reorg_plan.json").read_text(encoding="utf-8"))
BOXES = {int(n): b for n, b in PLAN["boxes"].items()}
PARTS = [(n, p) for n, b in BOXES.items() for p in b["parts"]]
RELATED = [{"mcu", "sensor"}, {"interface", "driver"}, {"display", "comms"},
           {"mechanical", "fastener"}, {"material", "tool"}]


def tool(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / "tools" / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# ------------------------------------------------------------- the layout
def test_the_blocks_follow_each_other_without_a_hole():
    blocks = PLAN["blocks"]
    assert blocks[0]["from"] == 1
    assert all(a["to"] + 1 == b["from"] for a, b in zip(blocks, blocks[1:]))
    assert len({b["category"] for b in blocks}) == len(blocks)
    assert {b["category"] for b in blocks} <= set(CATEGORY_LABELS)


def test_every_box_lies_in_the_block_of_its_category():
    block = {b["category"]: range(b["from"], b["to"] + 1) for b in PLAN["blocks"]}
    assert [n for n, b in BOXES.items() if n not in block[b["category"]]] == []


def test_a_row_of_ten_holds_one_category_or_two_related_ones():
    row, last = PLAN["rules"]["row"], max(b["to"] for b in PLAN["blocks"])
    for lo in range(1, last + 1, row):
        cats = {b["category"] for b in PLAN["blocks"] if b["from"] < lo + row and b["to"] >= lo}
        assert len(cats) == 1 or cats in RELATED, f"boxes {lo}-{lo + row - 1}: {cats}"


def test_a_container_is_a_whole_number_of_rows():
    assert PLAN["rules"]["container"] == CONTAINER_SIZE
    assert CONTAINER_SIZE % PLAN["rules"]["row"] == 0


def test_at_most_three_parts_in_a_box_and_a_pile_alone():
    for n, b in BOXES.items():
        names = {slug(p["name"]) for p in b["parts"]}
        assert len(names) <= PLAN["rules"]["perBox"], f"box {n}: {names}"
        if any(p["countType"] == "bulk" for p in b["parts"]):
            assert len(names) == 1, f"box {n}: a pile shares its box with {names}"


def test_every_box_has_a_short_label():
    assert [n for n, b in BOXES.items() if not 0 < len(b["label"]) <= 20] == []


# -------------------------------------------------------------- the moves
def test_every_part_comes_from_a_box_number():
    # The app derives the container from it; null would add a "Container 0".
    assert [p["name"] for _, p in PARTS if not (type(p["oldBox"]) is int and p["oldBox"] > 0)] == []


def test_a_part_has_one_destination():
    seen, twice = set(), []
    for _, p in PARTS:
        k = (slug(p["name"]), p["oldBox"])
        twice += [p["name"]] if k in seen else []
        seen.add(k)
    assert twice == ["Alligator clips"], "one pile for two boxes (71, 72): the only part that is split"


def test_two_parts_the_log_takes_for_one_never_share_a_box():
    # 'Screws <20 mm' and 'Screws ≥20 mm' have the same slug: in one box the newest row wins.
    for n, b in BOXES.items():
        spelling = {}
        for p in b["parts"]:
            assert spelling.setdefault(slug(p["name"]), p["name"]) == p["name"], f"box {n}"


def test_no_part_goes_to_the_box_with_its_own_old_number():
    same = {(n, p["name"]) for n, p in PARTS if p["oldBox"] == n and not p.get("seen")}
    assert same == {(11, "audio-wave sensor"), (11, "Capacitive touch sensor module"),
                    (36, "1-cell lithium-ion charger modules (USB-C, 600mA)")}, \
        "the app shows these as done at once; the three known ones are marked 'check' on paper"


# ----------------------------------------------------------- the documents
def test_the_document_says_what_the_plan_says():
    doc = (ROOT / "data" / "REORG_PLAN.md").read_text(encoding="utf-8")
    assert doc == tool("plan_doc").render(PLAN), "run: python tools/plan_doc.py"


def test_spans():
    spans = tool("plan_doc").spans
    assert spans([83, 84, 85, 86, 90]) == "83–86, 90"
    assert spans([24]) == "24"
    assert spans([]) == "geen"


# The PDF tells Arno what he still has to carry: never "placed" without the sheet saying so.
A, B = {"qty": 1, "countType": "exact"}, None
MOVE = {"name": "x", "oldBox": 5}


@pytest.mark.parametrize("part,box,here,there,expect", [
    (MOVE, 9, A, B, "todo"),
    (MOVE, 9, B, A, "placed"),
    (MOVE, 9, A, A, "todo"),                                  # half moved: the rest is still there
    (MOVE, 9, B, B, "gone"),
    ({**MOVE, "fromLabelled": True}, 9, A, B, "again"),
    ({**MOVE, "fromLabelled": True}, 9, B, A, "placed"),
    (MOVE, 5, A, A, "check"),                                 # same number: the sheet cannot know
    ({**MOVE, "seen": "2026-10-13"}, 5, A, A, "placed"),
    (MOVE, 5, B, B, "gone"),
])
def test_the_state_of_a_part(part, box, here, there, expect):
    pytest.importorskip("reportlab")
    assert tool("plan_pdf").state(part, box, here, there) == expect
