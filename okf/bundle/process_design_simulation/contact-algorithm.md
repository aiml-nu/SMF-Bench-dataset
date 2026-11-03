---
type: Model
title: contact algorithm
description: Numerical method enforcing non-penetration and friction between sheet nodes and tooling, critical to sheet FE stability.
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

Numerical method enforcing non-penetration and friction between sheet nodes and tooling, critical to sheet FE stability.

# Key facts

- Contact and friction algorithms are the most critical part of sheet forming FE programs because contact conditions change abruptly and derivatives are not smooth.[^R0578]
- The direct node projection scheme enforces impenetrability through equilibrium iteration, contact check, and nodal projection steps, but can suffer convergence problems in draw-in cases.[^R0578]
- The consistent full set method adds the contact pressure as an extra degree of freedom per contact node and solves equilibrium and contact together, giving better stability than direct node projection.[^R0578]
- The N-CFS variant measures contact error along the mesh normal and remains convergent for draw-in angles approaching 90 degrees, whereas the Z-CFS variant had convergence problems near 70 degrees.[^R0578]

# Equations

- $\begin{cases} F_I(\delta u) = F_E(\delta u) \\ D(x,y,z,t+\delta t)=0 \end{cases}$ — Full set governing equations: force equilibrium plus geometric non-penetration contact condition, where D is the contact error.[^R0578]

# Related concepts

- [coulomb friction law](/tribology/coulomb-friction-law.md)
- [mesh normal](/process_design_simulation/mesh-normal.md)
- [penalty method](/process_design_simulation/penalty-method.md)

[^R0578]: Chapter 11: sheetforming analysis - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 19, 20, 22, 23
