---
type: Property
title: stamping force
description: Required press tonnage estimated as the sum of shear-type contributions from precutting, perimeter cutting, punching, embossing and bending, using the sheet ultimate shear strength.
tags: []
sources:
- id: R0544
  resource: /references/R0544.md
  title: An Analytical Cost Estimation Approach for Generic Sheet Metal 3D Models
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Required press tonnage estimated as the sum of shear-type contributions from precutting, perimeter cutting, punching, embossing and bending, using the sheet ultimate shear strength.

# Key facts

- The stamping force is calculated by simplified parametric formulas rather than simulation because detailed boundary conditions are hard to specify.[^R0544]
- Each contribution is computed as a cut length multiplied by sheet thickness and ultimate shear strength.[^R0544]

# Equations

- $\text{RequiredTonnage} = \text{PrecuttingTonnage} + \text{PerimeterCutTonnage} + \text{PunchingTonnage} + \text{EmbossTonnage} + \text{BendingTonnage}$ — Total required press force; each term is a cut or bend length times thickness times ultimate shear strength.[^R0544]
- $\text{PerimeterCutTonnage} = \text{BlankPerimeter} \cdot \text{SheetmetalThickness} \cdot \text{UltimateShearStrength}$ — Shear force to cut the blank outline; perimeter in mm, thickness in mm, shear strength in consistent force-per-area units.[^R0544]

# Related concepts

- [progressive stamping](/process_design_simulation/progressive-stamping.md)
- [sheet metal thickness](/formability_failure/sheet-metal-thickness.md)

[^R0544]: An Analytical Cost Estimation Approach for Generic Sheet Metal 3D Models (2019), p. 10, 11
