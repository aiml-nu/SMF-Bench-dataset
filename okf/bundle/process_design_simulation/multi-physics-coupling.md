---
type: Operation
title: multi-physics coupling
description: Combining several physical fields (mechanics, diffusion, heat, electrics) in one simulation through thermodynamically consistent formulations or staggered/implicit solvers.
tags: []
sources:
- id: R0018
  resource: /references/R0018.md
  title: Modeling and simulation of microstructure in metallic systems based on multi-physics approaches
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Combining several physical fields (mechanics, diffusion, heat, electrics) in one simulation through thermodynamically consistent formulations or staggered/implicit solvers.

# Key facts

- A model is considered multi-physical when it couples at least two different fields representing two different physical phenomena.[^R0018]
- Inconsistent coupling of independently formulated equations can produce negative entropy production and nonphysical results, which thermodynamically consistent formulations avoid.[^R0018]
- In DAMASK, fields are solved in a fully coupled way with a staggered approach using FFT or finite element solvers; in MOOSE the implicit method solves coupled apps fully.[^R0018]

# Related concepts

- [phase-field method](/process_design_simulation/phase-field-method.md)
- [crystal plasticity](/plasticity/crystal-plasticity.md)
- [thermo-mechanical coupling](/rate_temperature/thermo-mechanical-coupling.md)

[^R0018]: Modeling and simulation of microstructure in metallic systems based on multi-physics approaches (2022), p. 2, 3, 5
