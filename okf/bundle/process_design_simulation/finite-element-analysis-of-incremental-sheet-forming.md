---
type: Model
title: finite element analysis of incremental sheet forming
description: Simulation of incremental forming to predict stress, force, thinning and failure before manufacture; computational cost is a major limitation.
tags: []
sources:
- id: R0405
  resource: /references/R0405.md
  title: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Simulation of incremental forming to predict stress, force, thinning and failure before manufacture; computational cost is a major limitation.

# Key facts

- Computation time in incremental forming simulation is long because the deformation proceeds in many small increments and the tool-sheet contact requires a very fine mesh.[^R0405]
- Adaptive re-meshing that refines the mesh near the tool reduced computation time by about 50% while matching fine-mesh results.[^R0405]
- Implicit solvers suit smooth nonlinear problems, whereas explicit solvers advance from the previous increment, need less memory and were preferred for ISF simulation for speed.[^R0405]

# Related concepts

- [adaptive meshing](/process_design_simulation/adaptive-meshing.md)
- [mesh size](/process_design_simulation/mesh-size.md)
- [explicit and implicit time integration](/process_design_simulation/explicit-and-implicit-time-integration.md)

[^R0405]: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.) (2023), p. 152, 153, 154
