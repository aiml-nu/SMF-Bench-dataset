---
type: Model
title: phase-field method
description: Continuum modeling approach that represents microstructure with smooth order-parameter fields whose gradients capture interfaces, used for moving-boundary and phase transformation problems.
tags: []
sources:
- id: R0018
  resource: /references/R0018.md
  title: Modeling and simulation of microstructure in metallic systems based on multi-physics approaches
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Continuum modeling approach that represents microstructure with smooth order-parameter fields whose gradients capture interfaces, used for moving-boundary and phase transformation problems.

# Key facts

- Phase-field models describe spatially resolved moving boundary problems and are built on continuum thermodynamics, with the generalized Cahn-Hilliard form used for entropic chemical potentials in inhomogeneous thermochemoelastic systems.[^R0018]
- In mesoscopic phase-field models the gradient energy length scale is physically well approximated by its sharp-interface limit and can be used as a mathematical convergence or numerical regularization parameter.[^R0018]
- In microscopic phase-field models there is no scale separation between the gradient energy length scale and the system length scale, whereas mesoscopic models have scale separation.[^R0018]
- Multiphase-field approaches impose the constraint that the sum of phase order parameters equals one, interpreting each as a phase volume fraction.[^R0018]

# Related concepts

- [crystal plasticity](/plasticity/crystal-plasticity.md)
- [cahn-hilliard model](/hardening_microstructure/cahn-hilliard-model.md)
- [multi-physics coupling](/process_design_simulation/multi-physics-coupling.md)

[^R0018]: Modeling and simulation of microstructure in metallic systems based on multi-physics approaches (2022), p. 2, 3, 4, 5
