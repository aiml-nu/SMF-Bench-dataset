---
type: Model
title: virtual work principle
description: Principle stating that the internal virtual work of stress equals the external virtual work of body and surface forces for any admissible virtual velocity field.
tags: []
sources:
- id: R0553
  resource: /references/R0553.md
  title: 'Chapter 3: finite elements for large deformation - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Principle stating that the internal virtual work of stress equals the external virtual work of body and surface forces for any admissible virtual velocity field.

# Key facts

- For the mechanical problem with body forces and prescribed surface tractions, the virtual work equality holds for any virtual velocity field.[^R0553]

# Equations

- $\int_\Omega \sigma:\dot{\varepsilon}^* dV - \int_\Omega \rho(g-\gamma)\cdot v^* dV - \int_{\partial\Omega_s} T_d\cdot v^* dS = 0$ — Virtual work balance: sigma is stress, epsilon-dot-star virtual strain rate, rho density, g gravity, gamma acceleration, v-star virtual velocity, T_d prescribed surface traction.[^R0553]

# Related concepts

- [galerkin method](/process_design_simulation/galerkin-method.md)

[^R0553]: Chapter 3: finite elements for large deformation - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 21
