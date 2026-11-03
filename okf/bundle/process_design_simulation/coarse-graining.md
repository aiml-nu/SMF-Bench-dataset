---
type: Operation
title: coarse-graining
description: Averaging over fine-scale subscales before adding their correction; it separates scales and stabilises multiple-scale simulation schemes.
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

Averaging over fine-scale subscales before adding their correction; it separates scales and stabilises multiple-scale simulation schemes.

# Key facts

- Separation between scales in multiple-scale methods is obtained by preventing resonances between scales, which ensures overall stabilisation of the scheme.[^R0018]
- Separation is achieved by coarse-graining (averaging) over the subscale before adding its correction.[^R0018]
- Machine-learning interpolation of material properties derived from interatomic potentials is based on low-order smooth interpolation, which naturally introduces a coarse-graining stabilising effect.[^R0018]

# Related concepts

- [finite element method](/process_design_simulation/finite-element-method.md)
- [machine-learned interatomic potential](/process_design_simulation/machine-learned-interatomic-potential.md)

[^R0018]: Modeling and simulation of microstructure in metallic systems based on multi-physics approaches (2022), p. 11
