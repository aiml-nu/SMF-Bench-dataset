---
type: Property
title: draw-in restraining force
description: Force that resists sheet draw-in at the blank edge, set in simulations from blank-holder pressure and friction or from drawbead behaviour.
tags: []
sources:
- id: R0578
  resource: /references/R0578.md
  title: 'Chapter 11: sheetforming analysis - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Force that resists sheet draw-in at the blank edge, set in simulations from blank-holder pressure and friction or from drawbead behaviour.

# Key facts

- For a flat blank holder without drawbead in 2D, the draw-in restraining force equals 2 times the friction coefficient times the blank-holder pressure times the area under the blank holder.[^R0578]
- In 3D, the nodal restraining force on boundary nodes is Fd = 2 mu P, where P is nodal blank-holder pressure and mu is the friction coefficient.[^R0578]
- With a drawbead, most of the restraining force comes from friction, bending and unbending in the drawbead rather than from sheet-tool friction, and it is determined by drawbead testing or solid-element simulation.[^R0578]
- In the 3D draw-in boundary condition, when the inward draw-in force exceeds Fd the boundary changes from stretch (fixed nodes) to draw, and it reverts to stretch if the force drops below Fd.[^R0578]

# Equations

- $|F_d| = 2\mu P_{bh} A$ — Draw-in restraining force for a flat blank holder: mu is friction coefficient, P_bh blank-holder pressure, A area under blank holder.[^R0578]

# Related concepts

- [blank holder force](/tooling_equipment/blank-holder-force.md)
- [friction](/tribology/friction.md)
- [drawbead](/tooling_equipment/drawbead.md)
- [consistent full set algorithm](/process_design_simulation/consistent-full-set-algorithm.md)

[^R0578]: Chapter 11: sheetforming analysis - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 35, 36, 37
