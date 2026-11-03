---
type: Equipment
title: stamping die
description: Geometry-specific tooling for shearing and forming sheet metal in presses, comprising a die set, punch, die plate and stripper plate.
tags:
- sheet metal
- tooling
- press working
- die design
- stamping
- die plate
aliases:
- sheet metal die
sources:
- id: R0146
  resource: /references/R0146.md
  title: Rapid Freeform Sheet Metal Forming Technology (RAFFT)
- id: R0533
  resource: /references/R0533.md
  title: 'Manufacturing Cost Estimating (ASM Handbook Vol. 22B: Metals Process Simulation)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
A sheet metal die is geometry-specific tooling used to shear or form sheet metal in presses. It typically comprises a basic die set, a punch held by the die set, a die plate, and a stripper plate that removes scrap at the end of fabrication. Such tooling is costly and slow to produce, which makes it less suited to low-volume work [^R0533][^R0146].

# Key facts

### Components
- A die typically has four components: a basic die set, a punch held by the die set that shears or forms the metal, a die plate through or on which the punch acts, and a stripper plate that removes scrap at the end of fabrication [^R0533].

### Press context
- Sheet metal presses have beds from 50 by 30 cm to 210 by 140 cm, press forces of 200 to 4500 kN, and speeds from 100 strokes/min down to 15 strokes/min in larger sizes [^R0533].

### Cost and lead time
- Large stamping die sets must be engineered, cast, machined and tested before production, which adds time and cost for low-volume runs [^R0146].

# Equations
- Recommended die thickness: $h_d=9+2.5\ln(U/U_{ms})\sqrt{V}\,h^2$, where $h_d$ is the recommended die thickness (mm), $U$ is the sheet ultimate tensile stress, $U_{ms}$ is the reference mild steel ultimate stress, $V$ is the production volume, and $h$ is the sheet thickness (mm) [^R0533].

# Practical guidance
- Die plate thickness recommendations depend on the ultimate tensile stress of the sheet, the required production volume and the sheet thickness [^R0533].

# Related concepts

- [sheet metal stamping](/process_design_simulation/sheet-metal-stamping.md)
- [double-sided incremental forming](/tooling_equipment/double-sided-incremental-forming.md)
- [empirical cost estimation](/economics_sustainability/empirical-cost-estimation.md)
- [springback residual](/springback_residual/springback-residual.md)

[^R0146]: Rapid Freeform Sheet Metal Forming Technology (RAFFT) (), p. 1
[^R0533]: Manufacturing Cost Estimating (ASM Handbook Vol. 22B: Metals Process Simulation) (2010), p. 3, 4
