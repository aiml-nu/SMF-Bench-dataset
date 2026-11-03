---
type: Model
title: flow formulation
description: Steady-state or rate formulation where stress depends only on strain rate and the virtual work equation is solved for nodal velocities.
tags: []
sources:
- id: R0552
  resource: /references/R0552.md
  title: 'Chapter 5: classification of finiteelement formulations - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Steady-state or rate formulation where stress depends only on strain rate and the virtual work equation is solved for nodal velocities.

# Key facts

- In the flow formulation the stress is a function of the strain-rate tensor only, and the nonlinear equations for nodal velocities are solved iteratively with Newton-Raphson.[^R0552]
- When stress derives from a viscoplastic potential the tangent stiffness matrix is symmetric.[^R0552]
- For nonstationary problems the flow formulation is a special case of the incremental formulation with displacement as unknown, since the position update is a simple Euler step.[^R0552]

# Equations

- $\int_\Omega \sigma(\dot{\varepsilon}):B\,dV - \int_{\partial\Omega_p} T^d\cdot N\,dS = 0$ — Discrete flow formulation virtual work equation for nodal velocities V[^R0552]

# Related concepts

- [rigid-plastic approximation](/plasticity/rigid-plastic-approximation.md)
- [newton-raphson method](/process_design_simulation/newton-raphson-method.md)

[^R0552]: Chapter 5: classification of finiteelement formulations - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 12, 13
