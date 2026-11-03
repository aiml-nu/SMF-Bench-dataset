---
type: Operation
title: finite element analysis of roll forming
description: Simulation of roll forming to predict stress, strain and end flare, typically with rigid rolls and simplified friction; results still need experimental verification.
tags: []
sources:
- id: R0352
  resource: /references/R0352.md
  title: Understanding and Controlling End-Flare Error in Rollforming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Simulation of roll forming to predict stress, strain and end flare, typically with rigid rolls and simplified friction; results still need experimental verification.

# Key facts

- The study used the Copra RF software with an implicit solver and eight-node hexahedral elements, with one element through the full strip thickness to capture through-thickness stress and strain gradients.[^R0352]
- Modelling assumptions included neglecting roll-strip friction, roll rotation and strain hardening from earlier operations, and treating rolls and shafts as rigid; these simplifications mean real tooling compliance, friction variation and springback are not captured.[^R0352]
- FEA cannot fully predict defects alone because material variability, unknown roll stand stiffness and mounting misalignment still require manual setup intervention and empirical verification.[^R0352]

# Related concepts

- [end flare](/springback_residual/end-flare.md)
- [plastic strain](/plasticity/plastic-strain.md)
- [springback](/springback_residual/springback.md)

[^R0352]: Understanding and Controlling End-Flare Error in Rollforming (2025), p. 2, 3, 7
