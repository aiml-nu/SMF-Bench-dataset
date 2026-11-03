---
type: Test Method
title: biaxial test
description: Simulated proportional biaxial loading of a single crystal or RVE with stress ratio sigma2/sigma1 = arctan(rho), used to generate yield surfaces.
tags: []
sources:
- id: R0131
  resource: /references/R0131.md
  title: Micromechanical Modeling of the Deformation of HCP Metals
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Simulated proportional biaxial loading of a single crystal or RVE with stress ratio sigma2/sigma1 = arctan(rho), used to generate yield surfaces.

# Key facts

- Biaxial simulations use 16 loading paths with equally spaced angles rho between 0 and 360 degrees, with unloading steps to obtain isocontours of plastic strain.[^R0131]
- Plastic work increment is computed from the trapezoidal sum of stress times strain increment over the two in-plane directions.[^R0131]

# Equations

- $W^j = W^{j-1} + \sum_{i=1}^{2} \frac{1}{2}\left(\sigma_i^{(j)}+\sigma_i^{(j-1)}\right)\left(\epsilon_i^{(j)}-\epsilon_i^{(j-1)}\right)$ — Accumulated plastic work W at increment j, with sigma_i stresses and epsilon_i strains in directions 1 and 2[^R0131]

# Related concepts

- [yield surface](/plasticity/yield-surface.md)
- [crystal plasticity](/plasticity/crystal-plasticity.md)

[^R0131]: Micromechanical Modeling of the Deformation of HCP Metals (2008), p. 47, 48
