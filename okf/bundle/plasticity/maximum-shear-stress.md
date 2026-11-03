---
type: Property
title: maximum shear stress
description: Largest shear stress in a stress state, acting on planes at 45 degrees to the principal planes, which governs yielding in polycrystalline metals.
tags:
- stress
- shear
- yielding
- principal stress
- plane stress
- slip
sources:
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The maximum shear stress is the largest shear stress component in a stress state, acting on planes inclined at about 45 degrees to the principal planes. In plane stress it equals half the difference of the principal stresses. Yielding in polycrystalline metals is governed by shear stress rather than average (hydrostatic) pressure.

# Key facts

### Plastic flow and yielding
- Plastic flow in polycrystalline metals occurs by slip on lattice planes when the shear stress reaches a critical value; slip is insensitive to normal stress on the slip planes [^R0412]
- Yielding is influenced by shear stresses and not by average pressure [^R0412]

### Orientation of maximum shear planes
- Maximum shear stress planes are at about 45 degrees to the principal directions [^R0412]
- In plane stress the maximum shear stress acts on a plane oriented at 45 degrees to the principal stress planes [^R0317]

# Equations
- Maximum shear stress in plane stress: $\tau_{max}=\frac{1}{2}\left[(\sigma_x-\sigma_y)^2+4\tau_{xy}^2\right]^{1/2}$, where $\sigma_x,\sigma_y$ are normal stresses, $\tau_{xy}$ is the in-plane shear stress; equals half the difference of principal stresses [^R0317]
- Maximum shear stresses on planes cutting principal axis pairs: $\tau_1 = (\sigma_1 - \sigma_2)/2$, $\tau_2 = (\sigma_2 - \sigma_3)/2$, $\tau_3 = (\sigma_3 - \sigma_1)/2$, where $\sigma_1,\sigma_2,\sigma_3$ are principal stresses and $\tau_1,\tau_2,\tau_3$ are the maximum shear stresses for the 1-2, 2-3 and 3-1 axis pairs [^R0412]

# Practical guidance
- No explicit recommendations are given in the notes.

# Related concepts

- [principal stress](/plasticity/principal-stress.md)
- [tresca yield criterion](/plasticity/tresca-yield-criterion.md)
- [yield locus](/plasticity/yield-locus.md)
- [yield function](/plasticity/yield-function.md)

[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 68
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 47, 48
