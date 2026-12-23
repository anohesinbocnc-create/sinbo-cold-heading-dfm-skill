#!/usr/bin/env python3
"""
sinbo_coldheading_dfm.py — quick cold heading (cold forming) DFM calculators.

Sinbo Precision · https://sinbo-machining.com
MIT License · Python 3.8+, zero third-party dependencies.

Usage examples:
    python sinbo_coldheading_dfm.py head     --wire 5 --head-dia 9
    python sinbo_coldheading_dfm.py blows    --wire 5 --head-vol 0.3
    python sinbo_coldheading_dfm.py thread   --size M5
    python sinbo_coldheading_dfm.py undercut --wire 5 --depth 2
    python sinbo_coldheading_dfm.py checklist
    python sinbo_coldheading_dfm.py list
"""
from __future__ import annotations

import argparse
import json
import math
import sys

CHECKLIST = [
    ("CH-01", "Wire / rod stock", "standard wire size; cold-formable material"),
    ("CH-02", "Head volume / blows", "head fills in 1–2 blows; D ≤ 2×d"),
    ("CH-03", "Thread rolling", "roll after heading; per ISO / DIN"),
    ("CH-04", "Piercing / slotting", "after heading in the die"),
    ("CH-05", "Undercut / extrusion", "within the material flow limit"),
    ("CH-06", "Material flow", "no folding / laps; grain flows"),
    ("CH-07", "Die life / stations", "count stations; minimum blows"),
    ("CH-08", "Tolerances", "head ±0.1 mm, thread per ISO"),
    ("CH-09", "Quantity", "≥ 5,000 pcs to justify a die"),
    ("CH-10", "Finish", "as-formed / plated / passivated"),
]

# rough single-blow head volume limit (mm³) by wire diameter
HEAD_VOL_LIMIT = {3: 0.05, 4: 0.12, 5: 0.25, 6: 0.45, 8: 0.9, 10: 1.6, 12: 2.5}
# approximate undercut depth limit (mm) by wire diameter
UNDCUT_LIMIT = {3: 1.0, 4: 1.5, 5: 2.0, 6: 2.5, 8: 3.5, 10: 4.5, 12: 5.5}


def _r(x, nd=2):
    return round(float(x), nd)


def head(wire, head_dia):
    if wire <= 0 or head_dia <= 0:
        raise SystemExit("wire and head-dia must be > 0")
    max_dia = 2.0 * wire
    warnings = []
    if head_dia > max_dia:
        warnings.append(f"head Ø{head_dia:g} > 2× wire Ø{wire:g} = {max_dia:g} mm — needs a multi-die / multi-blow process")
    return {"wire_dia_mm": _r(wire), "head_dia_mm": _r(head_dia),
            "max_single_blow_dia_mm": _r(max_dia), "warnings": warnings}


def blows(wire, head_vol):
    if wire <= 0 or head_vol <= 0:
        raise SystemExit("wire and head-vol must be > 0")
    limit = HEAD_VOL_LIMIT.get(wire)
    if limit is None:
        keys = sorted(HEAD_VOL_LIMIT)
        wire_key = next((k for k in reversed(keys) if k <= wire), keys[0])
        limit = HEAD_VOL_LIMIT[wire_key]
    if head_vol <= limit:
        verdict = "1 blow"
        warnings = []
    elif head_vol <= 2 * limit:
        verdict = "2 blows"
        warnings = []
    else:
        verdict = "3+ blows"
        warnings = [f"head volume {head_vol:g} mm³ > 2× single-blow limit {2*limit:g} mm³ — many stations / cost"]
    return {"wire_dia_mm": _r(wire), "head_volume_mm3": _r(head_vol, 3),
            "single_blow_limit_mm3": _r(limit, 3), "verdict": verdict, "warnings": warnings}


def thread(size):
    key = (size or "").strip().upper()
    if not key.startswith("M"):
        raise SystemExit("size must be a metric thread, e.g. M5")
    return {"thread": key, "process": "roll after heading", "note": "roll per ISO / DIN; roll before plating"}


def undercut(wire, depth):
    if wire <= 0 or depth <= 0:
        raise SystemExit("wire and depth must be > 0")
    limit = UNDCUT_LIMIT.get(wire)
    if limit is None:
        keys = sorted(UNDCUT_LIMIT)
        wire_key = next((k for k in reversed(keys) if k <= wire), keys[0])
        limit = UNDCUT_LIMIT[wire_key]
    if depth <= limit:
        verdict, warnings = "ok", []
    else:
        verdict = "too deep"
        warnings = [f"undercut depth {depth:g} mm > flow limit {limit:g} mm — folding / crack risk"]
    return {"wire_dia_mm": _r(wire), "undercut_depth_mm": _r(depth, 1),
            "flow_limit_mm": _r(limit, 1), "verdict": verdict, "warnings": warnings}


def main(argv=None):
    p = argparse.ArgumentParser(prog="sinbo_coldheading_dfm.py",
                               description="Sinbo Precision — cold heading DFM calculators.")
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--json", action="store_true", help="print JSON")
    sub = p.add_subparsers(dest="cmd", required=True)

    def add(name, help_text):
        return sub.add_parser(name, help=help_text, parents=[common])

    s = add("head", "head diameter vs wire")
    s.add_argument("--wire", type=float, required=True)
    s.add_argument("--head-dia", type=float, required=True)

    s = add("blows", "head volume vs blows")
    s.add_argument("--wire", type=float, required=True)
    s.add_argument("--head-vol", type=float, required=True, help="head volume, mm^3")

    s = add("thread", "thread rolling process")
    s.add_argument("--size", required=True)

    s = add("undercut", "undercut depth vs flow limit")
    s.add_argument("--wire", type=float, required=True)
    s.add_argument("--depth", type=float, required=True)

    add("checklist", "print the 10-point quick screen")
    add("list", "dump all data as JSON")

    args = p.parse_args(argv)

    def emit(r, txt):
        if args.json:
            print(json.dumps(r, indent=2))
        else:
            print(txt)

    if args.cmd == "head":
        r = head(args.wire, args.head_dia)
        txt = f"wire Ø{r['wire_dia_mm']:g} → head Ø{r['head_dia_mm']:g} (single blow max Ø{r['max_single_blow_dia_mm']:g})"
        for w in r["warnings"]:
            txt += "\nWARNING: " + w
        emit(r, txt); return 0

    if args.cmd == "blows":
        r = blows(args.wire, args.head_vol)
        txt = f"head volume {r['head_volume_mm3']:g} mm³ (wire Ø{r['wire_dia_mm']:g}) → {r['verdict']} (single blow limit {r['single_blow_limit_mm3']:g} mm³)"
        for w in r["warnings"]:
            txt += "\nWARNING: " + w
        emit(r, txt); return 0

    if args.cmd == "thread":
        r = thread(args.size)
        emit(r, f"{r['thread']} → {r['process']} ({r['note']})")
        return 0

    if args.cmd == "undercut":
        r = undercut(args.wire, args.depth)
        txt = f"undercut {r['undercut_depth_mm']:g} mm (wire Ø{r['wire_dia_mm']:g}) → {r['verdict']} (flow limit {r['flow_limit_mm']:g} mm)"
        for w in r["warnings"]:
            txt += "\nWARNING: " + w
        emit(r, txt); return 0

    if args.cmd == "checklist":
        rows = [f"{i + 1:>2}. {rid:<6} {name:<26} {rule}"
                for i, (rid, name, rule) in enumerate(CHECKLIST)]
        if args.json:
            print(json.dumps([{"id": a, "check": b, "guideline": c} for a, b, c in CHECKLIST], indent=2))
        else:
            print("Sinbo cold heading quick screen\n" + "\n".join(rows))
        return 0

    if args.cmd == "list":
        print(json.dumps({"head_vol_limit": HEAD_VOL_LIMIT, "undercut_limit": UNDCUT_LIMIT}, indent=2))
        return 0

    return 0


if __name__ == "__main__":
    sys.exit(main())