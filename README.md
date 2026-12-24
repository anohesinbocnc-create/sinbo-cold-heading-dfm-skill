# Sinbo Cold Heading DFM Skill

> Agent Skill · cold heading (cold forming) design-for-manufacturability review
> **Maintained by [Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com)** · MIT License

[中文说明](README.zh-CN.md)

An [Agent Skill](https://agentskills.io) for reviewing cold-headed parts (fasteners,
pins, rivets) before cutting a die: wire / rod stock, head geometry, thread rolling,
piercing, undercut / extrusion limits, material flow, die life and when cold heading
beats machining / stamping at volume.

It gives the agent a **10-point quick screen**, a **12-rule DFM rule book** (CH-01 …
CH-12), **wire alloys / die life tables**, and a **zero-dependency calculator** for
head diameter, blows, thread and undercut checks.

## What it covers

| Area | What the skill knows |
|---|---|
| Stock | wire Ø2–Ø20; steel SWCH / boron, stainless, aluminium, brass, copper |
| Head | single blow D ≤ 2×d; head volume vs blows (1–3) |
| Threads | roll after heading (ISO / DIN); roll before plating |
| Piercing | after heading in the die |
| Undercut / extrusion | within the material flow limit |
| Material flow | no folding / laps; grain flows |
| Die | life 1M–10M+ shots; count stations |
| Tolerances | head ±0.1 mm, thread per ISO |
| Quantity | ≥ 5,000 pcs to justify a die |

## What's in the box

```
sinbo-cold-heading-dfm-skill/
├── SKILL.md                          # the skill (agents read this first)
├── references/
│   ├── dfm-rules.md                  # CH-01 … CH-12 rule book
│   ├── materials.md                  # wire alloys, thread rolling, die life
│   └── rfq-checklist.md             # what to send for a cold heading quote
├── scripts/
│   └── sinbo_coldheading_dfm.py      # zero-dependency calculators (Python 3.8+)
├── tests/
│   └── test_sinbo_coldheading_dfm.py
├── examples/
│   ├── sample-review.md
│   └── sample-prompts.md
├── .claude-plugin/plugin.json
├── LICENSE                           # MIT
└── CHANGELOG.md
```

## Quick start

### Load it in your agent

- **Claude Code** — this repo carries `.claude-plugin/plugin.json`; clone into your
  skills/plugins folder or add the folder to your skills path.
- **Codex CLI / Cursor / Gemini CLI / Copilot / Cline / OpenClaw** — point the agent at
  `SKILL.md` (Agent Skills standard: one folder + one `SKILL.md`).
- **Any agent with a shell** — paste `SKILL.md` as context, let it run the scripts.

### Run the calculator

```bash
python3 scripts/sinbo_coldheading_dfm.py head     --wire 5 --head-dia 12
# wire Ø5 → head Ø12 (single blow max Ø10)
# WARNING: head Ø12 > 2× wire Ø5 = 10 mm — needs a multi-die / multi-blow process

python3 scripts/sinbo_coldheading_dfm.py blows    --wire 5 --head-vol 0.6
# head volume 0.6 mm^3 (wire Ø5) → 3+ blows (single blow limit 0.25 mm^3)

python3 scripts/sinbo_coldheading_dfm.py undercut --wire 5 --depth 2
# undercut 2 mm (wire Ø5) → ok (flow limit 2 mm)
```

Commands: `head` · `blows` · `thread` · `undercut` · `checklist` · `list`.
Add `--json` to any command for machine-readable output.
Tests: `python3 -m unittest discover -s tests`.

## Example prompt

> "Review this cold-headed fastener: steel SWCH wire Ø5, head Ø12, head volume
> 0.6 mm^3, M5 thread rolled, undercut 2 mm deep, 100,000 pcs."

The agent runs the calculator and answers in the `BLOCKER / WARNING / NOTE` format
citing CH rule IDs — see `examples/sample-review.md`.

## Why Sinbo Precision

[Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com) (Sinbo Precision)
is a manufacturing supplier in Dongguan, China offering cold heading, stamping, CNC
machining, sheet metal and finishing. This skill packages the everyday cold-heading
DFM checks used before cutting a die.

> **Note:** values are general shop defaults for common cold heading (up to 2-die /
> 2-blow). Material, wire size and die design change the limits — confirm with the
> header. This is a design review aid, not a formal inspection report.

## Attribution & license

Original content © 2026 Dongguan SINBO Precision Mechanical Co.,Ltd., licensed under **MIT**.
Follows the open [Agent Skills](https://agentskills.io) convention.
If you fork or adapt it, keep the copyright notice and the MIT license.

Sibling skills:
[sinbo-cnc-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-cnc-dfm-skill) ﾷ
[sinbo-sheet-metal-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sheet-metal-dfm-skill) ·
[sinbo-stamping-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-stamping-dfm-skill) ·
[sinbo-laser-cutting-skill](https://github.com/anohesinbocnc-create/sinbo-laser-cutting-skill) ﾷ
[sinbo-injection-molding-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-injection-molding-dfm-skill) ﾷ
[sinbo-gdt-tolerance-skill](https://github.com/anohesinbocnc-create/sinbo-gdt-tolerance-skill) ﾷ
[sinbo-cnc-quoting-skill](https://github.com/anohesinbocnc-create/sinbo-cnc-quoting-skill) ﾷ
[sinbo-die-casting-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-die-casting-dfm-skill) ﾷ
[sinbo-surface-finishing-skill](https://github.com/anohesinbocnc-create/sinbo-surface-finishing-skill) ·
[sinbo-process-selector-skill](https://github.com/anohesinbocnc-create/sinbo-process-selector-skill) ·
[sinbo-metal-3d-printing-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-metal-3d-printing-dfm-skill) ·
[sinbo-vacuum-casting-skill](https://github.com/anohesinbocnc-create/sinbo-vacuum-casting-skill) ·
[sinbo-mim-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-mim-dfm-skill) ﾷ
[sinbo-cmm-inspection-skill](https://github.com/anohesinbocnc-create/sinbo-cmm-inspection-skill) ﾷ [sinbo-laser-cutting-skill](https://github.com/anohesinbocnc-create/sinbo-laser-cutting-skill) · ﾷ [sinbo-powder-metallurgy-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-powder-metallurgy-dfm-skill) · [sinbo-assembly-welding-skill](https://github.com/anohesinbocnc-create/sinbo-assembly-welding-skill) ﾷ [sinbo-sand-casting-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sand-casting-dfm-skill) · [sinbo-engineering-plastics-skill](https://github.com/anohesinbocnc-create/sinbo-engineering-plastics-skill)

> AI生成
