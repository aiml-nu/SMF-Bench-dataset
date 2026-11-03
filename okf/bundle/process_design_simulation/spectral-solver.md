---
type: Equipment
title: spectral solver
description: FFT-based solver for mechanical equilibrium in crystal plasticity simulations, faster and more convergent than FEM under stress boundary conditions.
tags: []
sources:
- id: R0301
  resource: /references/R0301.md
  title: Modeling of the Stress Path-Dependent Strain Ratcheting Behaviour of 304L Stainless Steel Through Crystal Plasticity Frameworks
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

FFT-based solver for mechanical equilibrium in crystal plasticity simulations, faster and more convergent than FEM under stress boundary conditions.

# Key facts

- The spectral solver is based on a direct variational formulation and solves equilibrium in Fourier space using the Fast Fourier Transform.[^R0301]
- For stress-controlled loading the FEM solver had extreme convergence difficulty, while the spectral solver converged well; for combined axial and shear strain-controlled loading FEM needed up to twice the computation time.[^R0301]
- Spectral and FEM solvers gave very similar macroscopic stress responses for monotonic and cyclic strain-controlled loading.[^R0301]

# Related concepts

- [crystal plasticity](/plasticity/crystal-plasticity.md)
- [representative volume element](/process_design_simulation/representative-volume-element.md)

[^R0301]: Modeling of the Stress Path-Dependent Strain Ratcheting Behaviour of 304L Stainless Steel Through Crystal Plasticity Frameworks (2025), p. 4, 5, 6
