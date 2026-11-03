---
type: Model
title: siebel drawing force equation
description: Upper-bound based expression for wiredrawing force with Coulomb friction and small die angle.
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

Upper-bound based expression for wiredrawing force with Coulomb friction and small die angle.

# Key facts

- The drawing force rises with the friction coefficient and with the flow stress, and depends on the area reduction through the logarithmic strain term.[^R0317]

# Equations

- $F = A_1\left[\bar\sigma \ln\frac{A_0}{A_1} + \frac{\mu\bar\sigma}{\alpha}\ln\frac{A_0}{A_1} + \frac{2}{3\alpha}\bar\sigma\right]$ — Siebel wiredrawing force; A_0, A_1 inlet and outlet areas, mu friction coefficient, alpha half die cone angle in radians, sigma-bar mean flow stress[^R0317]

# Related concepts

- [drawing force](/process_design_simulation/drawing-force.md)
- [optimum die angle](/tooling_equipment/optimum-die-angle.md)

[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 422
