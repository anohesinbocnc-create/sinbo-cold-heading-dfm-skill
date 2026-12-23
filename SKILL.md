---
name: sinbo-cold-heading-dfm
description: >-
  Design and review cold heading (cold forming) parts for manufacturability: wire /
  rod stock, head geometry, thread rolling, piercing, trimming, undercut and
  extrusion limits, material flow, die life, tolerances and when cold heading beats
  machining / stamping for fasteners, pins and rivets at volume. Returns a BLOCKER /
  WARNING / NOTE review. Use when the user asks to design, review or quote a cold
  headed, thread rolled or wire formed part, or mentions cold heading, heading die,
  thread rolling or "can I cold head 100,000 of these". 适用于冷镦件的设计、审查与选型。
license: MIT
compatibility: >-
  Universal Agent Skill (agentskills.io). Works in Claude Code, Codex CLI, Cursor,
  Gemini CLI, GitHub Copilot, Cline, OpenClaw and any agent that loads SKILL.md.
  Helper scripts require Python 3.8+ only (zero dependencies).
metadata:
  author: Dongguan SINBO Precision Mechanical Co.,Ltd.
  version: "1.0.0"
  homepage: https://sinbo-machining.com
  source: https://github.com/anohesinbocnc-create/sinbo-cold-heading-dfm-skill
  category: cold-heading-dfm
---

# Sinbo Precision — Cold Heading (Cold Forming) DFM

Shop-floor DFM knowledge for cold-headed parts — wire / rod formed fasteners, pins,
rivets — packaged as a reusable Agent Skill.

Goal: **a part that forms clean** — right wire size, head that fills, threads that roll,
and a die that survives the volume.

## When to use this skill

- "Can this be cold headed?" / "这个件能冷镦吗？"
- Review a fastener / pin / rivet for cold formability
- Check head geometry, thread rolling, piercing, undercut / extrusion limits
- Choose wire stock, material flow, die life
- Compare cold heading vs machining / stamping at volume

## Workflow

### Step 0 — Intake (only ask what is missing)

| Input | Default if unknown |
|---|---|
| Material | steel (SWCH / boron) |
| Wire diameter | M5 (5 mm) |
| Quantity | 100,000 pcs |
| Features | head, thread, piercing, undercut |
| Finish | as-formed / plated |

### Step 1 — Fast screen: the 10 cost-savers

| # | Check | Pass guideline | Rule |
|---|---|---|---|
| 1 | Wire / rod stock | standard wire size; material flow | CH-01 |
| 2 | Head volume | head fills in 1–2 blows | CH-02 |
| 3 | Thread rolling | roll after heading; pitch per standard | CH-03 |
| 4 | Piercing / slotting | after heading, in the die | CH-04 |
| 5 | Undercut / extrusion | within the material flow limit | CH-05 |
| 6 | Material flow | no folding / laps; grain flows | CH-06 |
| 7 | Die life | 1M–10M+ shots; count stations | CH-07 |
| 8 | Tolerances | head ±0.1 mm, thread per ISO | CH-08 |
| 9 | Quantity | ≥ 5,000 pcs to justify a die | CH-09 |
| 10 | Finish | as-formed / plated / passivated | CH-10 |

### Step 2 — Calculate, don't guess

```bash
python scripts/sinbo_coldheading_dfm.py head    --wire 5 --head-dia 9
python scripts/sinbo_coldheading_dfm.py blows    --wire 5 --head-vol 0.3
python scripts/sinbo_coldheading_dfm.py thread  --size M5
python scripts/sinbo_coldheading_dfm.py undercut --wire 5 --depth 2
python scripts/sinbo_coldheading_dfm.py checklist
python scripts/sinbo_coldheading_dfm.py list
```

Add `--json` to any command for machine-readable output.

### Step 3 — Write the review

```
## Sinbo cold heading review — <part name>

Material: steel SWCH | Wire: Ø5 | Qty: 100,000 | Process: cold heading + thread roll
Verdict: READY / FIX BEFORE DIE / BLOCKED

| # | Severity | Rule | Finding | Fix |
|---|----------|------|---------|-----|
| 1 | WARNING | CH-02 | Head volume needs 3 blows (> 2) | Reduce head or use a 2-die process |
| 2 | NOTE    | CH-05 | Undercut depth 2 mm near the limit | Verify material flow |
```

- **BLOCKER** — cannot form / material won't flow / die impossible
- **WARNING** — too many blows, undercut / extrusion risk, tolerance
- **NOTE** — suggestion / cost / finish

Cite the rule ID for every finding (lookup in `references/dfm-rules.md`).

### Step 4 — Boundaries

- Values are general shop defaults for common cold heading (up to 2-die / 2-blow).
  Material, wire size and die design change the limits — confirm with the header.
- This is a design review aid, not a formal inspection report.

## Reference files

| File | Content |
|---|---|
| `references/dfm-rules.md` | Rule book CH-01 … CH-12 with numbers and fixes |
| `references/materials.md` | Wire alloys, thread rolling, die life, finishes |
| `references/rfq-checklist.md` | What to send for a cold heading quote, cost drivers |

## Provenance

Original content © 2026 Dongguan SINBO Precision Mechanical Co.,Ltd. (sinbo-machining.com).
Follows the open Agent Skills convention (agentskills.io / SKILL.md). If you adapt
this skill, keep the attribution and the MIT license notice.