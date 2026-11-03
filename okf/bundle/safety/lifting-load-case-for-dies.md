---
type: Practice
title: lifting load case for dies
description: Load case for a die lifted by its lifting lugs for transport and cleaning, modelled as a quasi-static load with a safety factor on weight.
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

Load case for a die lifted by its lifting lugs for transport and cleaning, modelled as a quasi-static load with a safety factor on weight.

# Key facts

- For slow transport lifting, the die weight was multiplied by a safety factor of 1.1 following the Swedish crane standard IKH 4.30.01.[^R0147]
- In the lifting case the lifting lug nodes were constrained in all degrees of freedom except x-axis rotation.[^R0147]
- A die must be able to be lifted from a single lifting lug on its own weight; the final design gave a maximum von Mises stress of 89 MPa there, below the 210 MPa yield stress.[^R0147]

# Equations

- $F_{lift}=\phi\, m\, g$ — Design lifting force: phi is the safety factor (1.1), m the die mass, g gravitational acceleration.[^R0147]

# Related concepts

- [yield stress](/plasticity/yield-stress.md)
- [topology optimization](/process_design_simulation/topology-optimization.md)

[^R0147]: Topology Optimization of a Stamping Die (2006), p. 57, 58, 74, 75, 78
