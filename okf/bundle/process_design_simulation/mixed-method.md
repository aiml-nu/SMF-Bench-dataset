---
type: Operation
title: mixed method
description: Formulation treating derivatives such as heat flux or stress as independent unknowns alongside primary variables, used for incompressible flow via a pressure unknown.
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

Formulation treating derivatives such as heat flux or stress as independent unknowns alongside primary variables, used for incompressible flow via a pressure unknown.

# Key facts

- In mixed formulations secondary unknowns such as heat flux or stress are introduced and linked to primary unknowns by a constitutive law and a conservation law.[^R0552]
- For incompressible viscoplastic flow the velocity and hydrostatic pressure are both unknowns and the incompressibility condition is recovered by differentiating the functional with respect to pressure.[^R0552]
- The shape functions for velocity and pressure cannot be chosen arbitrarily in mixed incompressible formulations.[^R0552]

# Equations

- $K_1(v,p)=\int_\Omega \phi(\dot{\varepsilon})dV - \int_\Omega p\,\mathrm{div}(v)dV - \int_{\partial\Omega_s} T^d\cdot v\,dS$ — Mixed functional for incompressible viscoplastic flow with velocity v, pressure p, potential phi[^R0552]

# Related concepts

- [flow formulation](/process_design_simulation/flow-formulation.md)
- [incompressibility](/process_design_simulation/incompressibility.md)

[^R0552]: Chapter 5: classification of finiteelement formulations - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 20, 21, 24
