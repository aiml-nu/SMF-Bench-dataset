---
type: Property
title: effective strain in extrusion welding
description: Effective strain across the extruded profile is nonuniform, increasing strongly from front to rear end.
tags: []
sources:
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Effective strain across the extruded profile is nonuniform, increasing strongly from front to rear end.

# Key facts

- Predicted effective strains at the front end of the extrusion are 2-3, while toward the back end they are 7-8.[^R0317]
- Deformation is predicted to be much more uniform over the profile thickness than over its length.[^R0317]
- Rear-end effective strains are 4-5 times the ideal homogeneous value of about 2.1, which is computed as ln(t0/t1).[^R0317]

# Equations

- $\bar{\varepsilon}_{ideal} = \ln(t_0/t_1) = \ln(100/12.4) = 2.1$ — Ideal homogeneous effective strain for thickness reduction from t0 to t1[^R0317]

# Related concepts

- [extrusion welding](/process_design_simulation/extrusion-welding.md)
- [finite element method](/process_design_simulation/finite-element-method.md)

[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 251, 252
