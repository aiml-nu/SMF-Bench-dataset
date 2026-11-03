---
type: Operation
title: morphing
description: Shape change of an FE mesh by dragging and translating element groups while keeping the number of elements and nodes constant, used for manual size refinement.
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

Shape change of an FE mesh by dragging and translating element groups while keeping the number of elements and nodes constant, used for manual size refinement.

# Key facts

- Morphing keeps mesh topology unchanged while element locations change, so element and node counts stay the same.[^R0147]
- Morphing areas with large displacements and high stresses, or small displacements and low stresses, were selected to add or remove material; the morphed die reduced maximum displacement by 33 % at constant weight.[^R0147]

# Related concepts

- [topology optimization](/process_design_simulation/topology-optimization.md)
- [maximum displacement](/testing_characterisation/maximum-displacement.md)

[^R0147]: Topology Optimization of a Stamping Die (2006), p. 71, 72, 73, 78
