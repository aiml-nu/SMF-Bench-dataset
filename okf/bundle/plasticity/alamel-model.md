---
type: Model
title: alamel model
description: Rate-independent statistical grain interaction crystal plasticity model in which grain pairs sharing a boundary are treated jointly with relaxations along the boundary.
tags: []
sources:
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Rate-independent statistical grain interaction crystal plasticity model in which grain pairs sharing a boundary are treated jointly with relaxations along the boundary.

# Key facts

- ALAMEL is a rate-independent statistical grain interaction model that takes a macroscopic velocity gradient or strain rate as input.[^R0407]
- The ALAMEL scheme treats neighbouring grain pairs jointly, allowing relaxation of the macroscopic velocity gradient by simple shear along the grain boundary.[^R0407]
- The polycrystal homogenised deviatoric stress is the volume-weighted average of grain stresses expressed in the sample frame.[^R0407]
- In the cup drawing study the discrete orientation set contained N=5000 orientations per initial texture.[^R0407]

# Equations

- $S_H = \left(\sum_{i=1}^{n} V_i\right)^{-1} \sum_{i=1}^{n} V_i s_i$ — Homogenised deviatoric stress S_H is the volume average of grain deviatoric stresses s_i, with V_i the volume of grain i.[^R0407]

# Related concepts

- [crystal plasticity](/plasticity/crystal-plasticity.md)
- [taylor ambiguity](/plasticity/taylor-ambiguity.md)
- [texture evolution](/hardening_microstructure/texture-evolution.md)
- [hierarchical multi-scale model](/process_design_simulation/hierarchical-multi-scale-model.md)

[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 115, 119, 124, 125
