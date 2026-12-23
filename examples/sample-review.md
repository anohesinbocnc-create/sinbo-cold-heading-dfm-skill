# Example — Sinbo cold heading review

**Input prompt:** "Review this cold-headed fastener: steel SWCH wire Ø5, head Ø12,
head volume 0.6 mm^3, M5 thread rolled, undercut 2 mm deep, 100,000 pcs."

**Calculator runs**

```text
$ python3 scripts/sinbo_coldheading_dfm.py head --wire 5 --head-dia 12
wire Ø5 → head Ø12 (single blow max Ø10)
WARNING: head Ø12 > 2× wire Ø5 = 10 mm — needs a multi-die / multi-blow process

$ python3 scripts/sinbo_coldheading_dfm.py blows --wire 5 --head-vol 0.6
head volume 0.6 mm^3 (wire Ø5) → 3+ blows (single blow limit 0.25 mm^3)
WARNING: head volume 0.6 mm^3 > 2× single-blow limit 0.5 mm^3 — many stations / cost

$ python3 scripts/sinbo_coldheading_dfm.py undercut --wire 5 --depth 2
undercut 2 mm (wire Ø5) → ok (flow limit 2 mm)

$ python3 scripts/sinbo_coldheading_dfm.py thread --size M5
M5 → roll after heading (roll per ISO / DIN; roll before plating)
```

**Output**

## Sinbo cold heading review — fastener

Material: steel SWCH | Wire: Ø5 | Qty: 100,000 | Process: cold heading + thread roll
Verdict: **FIX BEFORE DIE**

| # | Severity | Rule | Finding | Fix |
|---|----------|------|---------|-----|
| 1 | WARNING | CH-02 | Head Ø12 > 2× wire Ø5 = 10 mm → needs multi-die | Use a 2-die / 2-blow process |
| 2 | WARNING | CH-02 | Head volume 0.6 mm^3 needs 3+ blows | Reduce head or accept more stations |
| 3 | NOTE | CH-03 | M5 thread rolled after heading | OK — roll before plating |
| 4 | NOTE | CH-05 | Undercut 2 mm at the flow limit | Verify material flow |

**Cost hints:** a 2-die / 2-blow process is standard for this head; a 3-blow
design adds stations and cost.

> General shop defaults — confirm with the header.

> AI生成
