---
type: Model
title: multi-level finite element method
description: FE2 approach embedding a micro-scale RVE finite element computation at each macroscopic integration point to supply the constitutive response.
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

FE2 approach embedding a micro-scale RVE finite element computation at each macroscopic integration point to supply the constitutive response.

# Key facts

- In ML-FEM (FE2), the micro RVE provides a homogenized stiffness matrix returned to the macroscopic integration point, so no analytical macroscopic constitutive law is needed.[^R0407]
- FE2 is excessively costly for dense macroscopic meshes, so practical applications remain limited.[^R0407]

# Related concepts

- [crystal plasticity finite element method](/process_design_simulation/crystal-plasticity-finite-element-method.md)

[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 102, 103
