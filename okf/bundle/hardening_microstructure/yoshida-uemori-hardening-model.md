---
type: Model
title: yoshida-uemori hardening model
description: Nonlinear kinematic hardening model using a translating yield surface and an evolving bounding surface, used for anisotropic sheet metal material description (LS-DYNA MAT 125).
tags: []
sources:
- id: R0069
  resource: /references/R0069.md
  title: 'A Comprehensive Benchmark Dataset for Sheet Metal Forming: Advancing Machine Learning and Surrogate Modelling in Process Simulations'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Nonlinear kinematic hardening model using a translating yield surface and an evolving bounding surface, used for anisotropic sheet metal material description (LS-DYNA MAT 125).

# Key facts

- In the yield surface and bounding surface description, the yield surface translates without changing size during deformation while the bounding surface changes in size and position.[^R0069]
- The LS-DYNA material type MAT 125 combines this nonlinear kinematic hardening with transverse anisotropy and can take an optional load curve for stress versus effective plastic strain.[^R0069]
- Anisotropic constants are obtained from tensile, compression, shear and multiaxial tests followed by iterative numerical optimisation to fit the model.[^R0069]

# Related concepts

- [springback](/springback_residual/springback.md)
- [anisotropy](/plasticity/anisotropy.md)
- [deep drawing](/process_design_simulation/deep-drawing.md)

[^R0069]: A Comprehensive Benchmark Dataset for Sheet Metal Forming: Advancing Machine Learning and Surrogate Modelling in Process Simulations (2025), p. 2
