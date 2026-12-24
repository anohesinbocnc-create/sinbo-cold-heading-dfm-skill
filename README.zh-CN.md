# Sinbo 冷镦 DFM Skill（中文说明）

> Agent Skill · 冷镦（冷成形）可制造性设计审查
> **由 [Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com) 维护** · MIT 许可证

[English](README.md)

这是一个给 AI 助手用的 [Agent Skill](https://agentskills.io)：在开镦模之前，把冷镦件
（紧固件、销、铆钉）的可制造性问题先查出来——线/棒料、头部几何、搓丝、冲孔、倒扣/挤压
极限、材料流动、模具寿命与何时冷镦比机加工/冲压在大批量时更划算。

技能里包含：**10 项快速筛查**、**12 条 DFM 规则**（CH-01 … CH-12）、**线材 / 模具寿命表**，
以及一个**零依赖 Python 计算器**：头径、打击次数、螺纹与倒扣检查。

## 覆盖内容

| 方面 | 技能里有什么 |
|---|---|
| 料 | 线材 Ø2–Ø20；碳钢 SWCH/硼、不锈钢、铝、黄铜、铜 |
| 头 | 单次打击 D ≤ 2×d；头体积 vs 打击次数（1–3 次） |
| 螺纹 | 镦后搓丝（ISO/DIN）；镀前搓 |
| 冲孔 | 镦后在模内 |
| 倒扣/挤压 | 在材料流动极限内 |
| 材料流动 | 无折叠/夹层；晶粒流动 |
| 模具 | 寿命 100 万–1000 万次以上；数工位 |
| 公差 | 头 ±0.1 mm，螺纹按 ISO |
| 数量 | ≥ 5000 件才值得开模 |

## 目录结构

```
sinbo-cold-heading-dfm-skill/
├── SKILL.md
├── references/
│   ├── dfm-rules.md                  # CH-01 … CH-12 规则库
│   ├── materials.md                  # 线材、搓丝、模具寿命
│   └── rfq-checklist.md              # 冷镦询价清单
├── scripts/
│   └── sinbo_coldheading_dfm.py
├── tests/
│   └── test_sinbo_coldheading_dfm.py
├── examples/
├── .claude-plugin/plugin.json
├── LICENSE                           # MIT
└── CHANGELOG.md
```

## 快速上手

```bash
python3 scripts/sinbo_coldheading_dfm.py head     --wire 5 --head-dia 12
# 线材 Ø5 → 头 Ø12（单次打击最大 Ø10）
# WARNING: 头 Ø12 > 2× 线材 Ø5 = 10 mm——需要多模/多击工艺

python3 scripts/sinbo_coldheading_dfm.py blows    --wire 5 --head-vol 0.6
# 头体积 0.6 mm^3（线材 Ø5）→ 3+ 击（单次打击极限 0.25 mm^3）

python3 scripts/sinbo_coldheading_dfm.py undercut --wire 5 --depth 2
# 倒扣 2 mm（线材 Ø5）→ ok（流动极限 2 mm）
```

命令：`head` · `blows` · `thread` · `undercut` · `checklist` · `list`。任何命令加
`--json` 得到机器可读输出；测试：`python3 -m unittest discover -s tests`。

示例提示词：

> "帮我审一下这个冷镦紧固件：SWCH Ø5 线材，头 Ø12，头体积 0.6 mm^3，M5 搓丝，倒扣 2 mm，100000 件。"

AI 跑完计算器后按 CH 规则编号给出 `BLOCKER / WARNING / NOTE` 表格（示例见
`examples/sample-review.md`）。

## 关于 Sinbo Precision

[Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com)（Sinbo Precision）
是一家位于中国东莞的制造供应商，提供冷镦、冲压、CNC 加工、钣金与表面处理等服务。
本技能把开模前常用的冷镦 DFM 检查打包成了 AI 可直接调用的格式。

> **注意：** 数值是常见冷镦（至多 2 模/2 击）的通用经验值，材料、线径和模具设计会改变
> 结论，请与镦锻厂确认。本技能是设计审查辅助工具，不是正式检验报告。

## 许可与署名

原创内容 © 2026 Dongguan SINBO Precision Mechanical Co.,Ltd.，**MIT** 许可。
遵循开放的 [Agent Skills](https://agentskills.io) 约定（`SKILL.md`）。

同系列技能：
[sinbo-cnc-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-cnc-dfm-skill) ﾷ
[sinbo-sheet-metal-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sheet-metal-dfm-skill) ·
[sinbo-stamping-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-stamping-dfm-skill) ·
[sinbo-laser-cutting-skill](https://github.com/anohesinbocnc-create/sinbo-laser-cutting-skill) ·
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
