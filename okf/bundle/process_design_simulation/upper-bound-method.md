---
type: Operation
title: upper bound method
description: Energy-based method computing power from a assumed velocity field; the best trial field gives the lowest energy and an estimate of load that is at or above the true value.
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

Energy-based method computing power from a assumed velocity field; the best trial field gives the lowest energy and an estimate of load that is at or above the true value.

# Key facts

- If the assumed velocity field differs from the real one, the computed energy exceeds the real energy, so upper bound load estimates are larger than or equal to the real load.[^R0317]
- Total power equals internal deformation power plus shear power at velocity discontinuities plus frictional power.[^R0317]
- Shear power across a velocity discontinuity is k times the magnitude of the velocity jump integrated over the discontinuity area, with k equal to sigma-bar divided by sqrt(3) by the von Mises criterion.[^R0317]
- For cylinder compression the upper bound method gives the same force as the slab method.[^R0317]

# Equations

- $\dot{W}_T = F v_s = \int_V \bar{\sigma}\dot{\bar{\varepsilon}}\,dV + \int_A k|v|\,dA + \int_A \tau_i v_i\,dA$ — Total power: F applied load, v_s die speed, deformation, shear and friction power terms; k shear flow stress[^R0317]

# Related concepts

- [velocity discontinuity](/plasticity/velocity-discontinuity.md)
- [friction factor](/tribology/friction-factor.md)
- [flow stress](/plasticity/flow-stress.md)

[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 225, 226, 227, 228
