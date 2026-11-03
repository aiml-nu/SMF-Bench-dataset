---
type: Operation
title: forming load mapping
description: Transfer of contact pressure and drawbead forces from a forming simulation to the solid FE model of the die using node and element interpolation.
tags: []
sources:
- id: R0147
  resource: /references/R0147.md
  title: Topology Optimization of a Stamping Die
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Transfer of contact pressure and drawbead forces from a forming simulation to the solid FE model of the die using node and element interpolation.

# Key facts

- Loads were mapped from the rigid shell mesh of the LS-Dyna forming simulation to a deformable shell mesh and then to solid elements using a modified Delaunay-based interpolation.[^R0147]

# Related concepts

- [blank holder force](/tooling_equipment/blank-holder-force.md)
- [drawbead](/tooling_equipment/drawbead.md)
- [topology optimization](/process_design_simulation/topology-optimization.md)

[^R0147]: Topology Optimization of a Stamping Die (2006), p. 57
