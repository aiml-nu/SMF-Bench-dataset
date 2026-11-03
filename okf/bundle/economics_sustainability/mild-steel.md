---
type: Material
title: mild steel
description: Low-carbon steel widely used as sheet material in press brake fabrication and as a low-cost die infill, measured with Manufacturers' Standard Gauge.
tags:
- mild steel
- sheet metal
- gauge
- press brake
- bend radius
- tooling
sources:
- id: R0145
  resource: /references/R0145.md
  title: Large Scale Metal Additive Manufacturing for Stamping Dies (ORNL/TM-2022/2583, CRADA final report)
- id: R0232
  resource: /references/R0232.md
  title: 'Sheet Metal Gauge Chart: Complete Thickness Reference for Steel, Aluminum & Stainless'
- id: R0233
  resource: /references/R0233.md
  title: Sheet Metal Gauge Table | Steel, Aluminum, Copper, and Brass
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Mild steel is a low-carbon steel and the most common sheet material for press brake fabrication. Its sheet thickness is specified with the Manufacturers' Standard Gauge. It is also used as low-cost core infill in printed dies.

# Key facts

### Gauge and thickness
- Mild steel sheet uses the Manufacturers' Standard Gauge, and the reference chart values are based on ASTM A1008; for example, 14-gauge is 1.897 mm and 16-gauge is 1.519 mm [^R0232]
- Mild steel and galvanized steel have identical gauge thickness values in the reference table across all listed gauges [^R0233]
- Gauge-to-thickness values for mild steel serve as a baseline in the gauge table [^R0232][^R0233]

### Bending
- Minimum inside bend radius for a 90 degree bend in mild steel is about equal to material thickness, for example 1.5 mm for 16-gauge (1.519 mm) [^R0232]

### Tooling use
- The die core was mild steel (Lincoln L-59) infill, chosen to provide a cost savings over an all-stainless build [^R0145]

# Practical guidance
- For a 90 degree bend in mild steel, plan a minimum inside bend radius of about one material thickness, for example 1.5 mm for 16-gauge [^R0232]
- Use mild steel as die core infill where cost savings over an all-stainless build are wanted [^R0145]

# Related concepts

- [sheet metal gauge](/testing_characterisation/sheet-metal-gauge.md)
- [410 stainless steel](/hardening_microstructure/410-stainless-steel.md)
- [wire arc additive manufacturing](/tooling_equipment/wire-arc-additive-manufacturing.md)
- [minimum bend radius](/formability_failure/minimum-bend-radius.md)
- [springback](/springback_residual/springback.md)
- [sheet metal thickness](/formability_failure/sheet-metal-thickness.md)
- [galvanized steel](/tooling_equipment/galvanized-steel.md)

[^R0145]: Large Scale Metal Additive Manufacturing for Stamping Dies (ORNL/TM-2022/2583, CRADA final report) (2022), p. 7, 9
[^R0232]: Sheet Metal Gauge Chart: Complete Thickness Reference for Steel, Aluminum & Stainless (2026), p. 2, 3, 8, 10
[^R0233]: Sheet Metal Gauge Table | Steel, Aluminum, Copper, and Brass (), p. 1, 9
