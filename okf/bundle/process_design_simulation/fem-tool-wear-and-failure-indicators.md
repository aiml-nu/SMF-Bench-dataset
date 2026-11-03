---
type: Model
title: FEM tool wear and failure indicators
description: Non-dimensional indicators from finite element simulation of tool wear (shear stress over hardness) and tool damage (von Mises stress minus residual coating stress over die yield stress), validated against maintenance records.
tags: []
sources:
- id: R0484
  resource: /references/R0484.md
  title: A Data-Based Tool Failure Prevention Approach in Progressive Die Stamping
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Non-dimensional indicators from finite element simulation of tool wear (shear stress over hardness) and tool damage (von Mises stress minus residual coating stress over die yield stress), validated against maintenance records.

# Key facts

- The wear indicator is the ratio of the highest shear stress on the tool surface to the Vickers hardness of the tool surface.[^R0484]
- The damage indicator is positive only for tools at non-negligible failure risk, and in the case 2 comparison it was non-zero for the three tools with the most maintenance interventions.[^R0484]

# Related concepts

- [tool wear](/tooling_equipment/tool-wear.md)
- [tool failure](/quality_defects/tool-failure.md)
- [finite element simulation](/process_design_simulation/finite-element-simulation.md)

[^R0484]: A Data-Based Tool Failure Prevention Approach in Progressive Die Stamping (2023), p. 5, 6
