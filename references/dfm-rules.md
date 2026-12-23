# Sinbo Precision — Cold Heading DFM Rule Book

Rule IDs `CH-01` … `CH-12`. Shop defaults for cold heading (cold forming) of wire /
rod into fasteners, pins, rivets. Confirm with the header: wire size, material and die
design change the limits.

**Severity scale:** `BLOCKER` = cannot form / material won't flow ﾷ
`WARNING` = too many blows, undercut / extrusion risk, tolerance · `NOTE` = suggestion.

Symbols: **d** = wire diameter · **D** = head diameter · **V** = head volume.

---

### CH-01 — Wire / rod stock

- Standard wire sizes: **Ø2–Ø20 mm** (more common Ø3–Ø12).
- Materials: steel SWCH / boron (most common), stainless 304/316, aluminium,
  brass, copper.
- Material must flow plastically at room temperature — hardened / spring steel
  resists cold forming.
- **Fix:** pick a cold-formable wire; avoid hardened / spring materials.

### CH-02 — Head volume and blows

- A head fills in **1–2 blows** typical; more blows = more stations / dies = cost.
- Head diameter ≤ **2× wire diameter** for a single blow; larger heads need
  multi-die / multi-blow.
- **Fix:** reduce head size or use a 2-die process for large heads.

### CH-03 — Thread rolling

- Threads are **rolled after heading** (not cut) — stronger, faster, no chip.
- Roll per ISO / DIN standard (M3–M12 typical); roll before plating.
- **Fix:** roll after heading; follow the thread standard.

### CH-04 — Piercing / slotting

- Cross pierced holes, slots and internal features are done **after heading** in
  the die (or secondary machining).
- Keep piercing within the die capability; deep / off-center piercing distorts.
- **Fix:** pierce in the die; keep features near the axis.

### CH-05 — Undercut and extrusion

- Undercuts / extrusions are formed in the die — within the material flow limit.
- Deep undercuts (> ~2 mm on Ø5) may fold / crack the material.
- **Fix:** keep undercuts shallow; verify material flow.

### CH-06 — Material flow

- The grain flows with the form — no folding, laps or cracks.
- Avoid sharp re-entrant corners in the head (stress concentration).
- **Fix:** round the head; avoid sharp internal corners.

### CH-07 — Die life and stations

- Die life: **1M–10M+ shots** (steel dies); more stations = more dies = cost.
- 1-die / 1-blow → simple parts; 2-die / 2-blow → larger heads / features.
- **Fix:** count stations; choose the minimum blows.

### CH-08 — Tolerances

| Feature | Typical |
|---|---|
| Head diameter | ±0.1 mm |
| Head height | ±0.2 mm |
| Thread | per ISO / DIN |
| Piercing position | ±0.1 mm |
| Length | ±0.3 mm |

- Cold heading is ±0.1 mm typical; tighter needs machining.
- **Fix:** state critical dims; machine tight fits after.

### CH-09 — Quantity

- Sweet spot: **≥ 5,000 pcs** (die pays off).
- < 5,000 pcs: machining / stamping cheaper.
- **Fix:** compare cold heading vs machining at the volume.

### CH-10 — Finish

- As-formed / tumbled, zinc plate, passivation, lubricant.
- Plating after thread rolling (don't plate the rolled thread).
- **Fix:** state finish; plate after rolling.

### CH-11 — Secondary operations

- Machining (thread relief, machining after), thread rolling, plating, passivation,
  heat treat (for some steels).
- **Fix:** plan secondary ops in the quote.

### CH-12 — Cost notes

Cold heading cost = **die (NRE)** + **wire** + **heading** + **secondary**:

1. **Die** — steel tool, high one-off; more stations = more cost.
2. **Wire** — per part weight (cheap for steel).
3. **Heading** — strokes per part × cycle time (very fast).
4. **Secondary** — thread roll, pierce, plate, machine.
5. **Quantity** — die amortised; break-even ~5,000–50,000 pcs.

**When cold heading wins:** high volume fasteners, pins, rivets, simple formed parts.
**When it loses:** low volume, complex 3D, tight tolerance, non-cold-formable material.

> AI生成
