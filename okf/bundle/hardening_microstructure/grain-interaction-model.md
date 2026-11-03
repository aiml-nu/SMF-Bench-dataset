---
type: Model
title: grain interaction model
description: Cluster-based homogenization that treats small groups of interacting grains, assuming the cluster average plastic velocity gradient equals the macroscopic one.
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

Cluster-based homogenization that treats small groups of interacting grains, assuming the cluster average plastic velocity gradient equals the macroscopic one.

# Key facts

- Cluster (grain interaction) models homogenize small clusters of grains and assume the average plastic velocity gradient of a cluster equals the macroscopic velocity gradient.[^R0407]
- In the ALAMEL model, the extent of relaxation within a two-grain cluster is found by minimizing the collective plastic work in the cluster.[^R0407]

# Related concepts

- [relaxed constraint Taylor model](/hardening_microstructure/relaxed-constraint-taylor-model.md)
- [crystal plasticity finite element method](/process_design_simulation/crystal-plasticity-finite-element-method.md)

[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 97
