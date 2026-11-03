---
type: Property
title: sheet metal thickness
description: Sheet metal thickness is the actual thickness of a sheet for a given gauge number and material, specified in inches, millimetres, or gauge numbers, with gauge-to-thickness values differing by material.
tags:
- sheet metal
- thickness
- gauge
- materials
- bead roller
- design
sources:
- id: R0187
  resource: /references/R0187.md
  title: Eastwood Metal Bead Roller with Dies
- id: R0233
  resource: /references/R0233.md
  title: Sheet Metal Gauge Table | Steel, Aluminum, Copper, and Brass
- id: R0237
  resource: /references/R0237.md
  title: Sheet Metal Thickness Standards & Gauge Charts
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Sheet metal thickness is the actual physical thickness of a sheet for a given gauge number and material, listed in reference tables in inches and millimetres. It can be specified directly as an exact measurement in millimetres or inches, or by a gauge number, and the gauge scale is not linear [^R0233][^R0237]. The same gauge number corresponds to different thicknesses depending on material [^R0233].

# Key facts

### Gauge-to-thickness values by material
- Mild steel: gauge 3 is 0.2391 in (6.07 mm), gauge 10 is 0.1345 in (3.42 mm), gauge 12 is 0.1046 in (2.66 mm), gauge 18 is 0.0478 in (1.21 mm), gauge 30 is 0.0120 in (0.30 mm) [^R0233]
- Aluminum: gauge 12 is 0.0808 in (2.05 mm), gauge 18 is 0.0403 in (1.02 mm); at a given gauge, aluminum is thinner than mild steel [^R0233]
- Stainless steel: gauge 3 is 0.2500 in (6.35 mm), gauge 30 is 0.0125 in (0.32 mm); stainless is thicker than mild steel at the same gauge number across the table [^R0233]
- Copper and brass: identical thickness values in the table, for example gauge 12 is 0.0808 in (2.05 mm) for both [^R0233]

### Specification and selection
- Thickness can be specified in mm, in inches, or by gauge number; the choice affects design and cost [^R0237]
- A 10 gauge steel sheet (about 3.4 mm) suits heavy-duty structural components [^R0237]

### Bead roller maximum forming gauge
- Maximum gauge a bead roller can form depends on material: steel 18 gauge, aluminum 16 gauge, stainless steel 20 gauge for this manual bead roller [^R0187]
- Specifications are approximate and subject to change according to the manufacturer [^R0187]

# Practical guidance
- Choose the thickness early in design, since it matters for the final part [^R0237]
- Select the thinnest acceptable gauge to reduce material waste and production cost [^R0237]

# Related concepts

- [bead roller](/tooling_equipment/bead-roller.md)
- [bead rolling](/tooling_equipment/bead-rolling.md)
- [sheet metal gauge](/testing_characterisation/sheet-metal-gauge.md)
- [mild steel](/economics_sustainability/mild-steel.md)
- [stainless steel](/hardening_microstructure/stainless-steel.md)
- [galvanized steel](/tooling_equipment/galvanized-steel.md)
- [aluminum sheet](/plasticity/aluminum-sheet.md)
- [copper sheet](/tooling_equipment/copper-sheet.md)
- [brass sheet](/tooling_equipment/brass-sheet.md)
- [sheet metal gauge system](/economics_sustainability/sheet-metal-gauge-system.md)
- [material cost](/economics_sustainability/material-cost.md)

[^R0187]: Eastwood Metal Bead Roller with Dies (), p. 1, 4
[^R0233]: Sheet Metal Gauge Table | Steel, Aluminum, Copper, and Brass (), p. 1, 2, 4, 6, 9
[^R0237]: Sheet Metal Thickness Standards & Gauge Charts (), p. 1, 2, 26
