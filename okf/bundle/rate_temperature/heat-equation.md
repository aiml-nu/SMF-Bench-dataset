---
type: Equation
title: heat equation
description: Conservation of heat in a body relating temperature rate to conduction and internal heat sources; the form for deformed bodies adds plastic work dissipation.
tags: []
sources:
- id: R0581
  resource: /references/R0581.md
  title: 'Chapter 7: thermomechanical principles - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Conservation of heat in a body relating temperature rate to conduction and internal heat sources; the form for deformed bodies adds plastic work dissipation.

# Key facts

- For an essentially undeformable body the heat equation is rho c dT/dt = div[k grad(T)] + w-dot, where the source term w-dot represents internal heat generation such as plastic deformation, chemical or electrical dissipation.[^R0581]
- In steady state with no internal source and constant conductivity, the temperature field satisfies the Laplace equation, Laplacian of T equal to zero.[^R0581]
- For deforming bodies the material derivative must be used, and plastic work contributes a term sigma:epsilon-dot-p; the thermoelastic coupling term is often neglected in practice.[^R0581]

# Equations

- $\rho c \frac{\partial T}{\partial t} = \nabla\cdot[k\nabla T] + \dot{w}$ — Heat equation; rho density, c specific heat, T temperature, t time, k thermal conductivity, w-dot internal heat source rate per unit volume[^R0581]
- $\rho c \dot{T} = \nabla\cdot[k\nabla T] + \sigma:\dot{\varepsilon}^p$ — Heat equation for plastic deformation where all plastic work becomes heat; sigma stress, epsilon-dot-p plastic strain rate[^R0581]

# Related concepts

- [fourier law](/rate_temperature/fourier-law.md)
- [plastic work heat generation](/rate_temperature/plastic-work-heat-generation.md)
- [thermal conductivity](/rate_temperature/thermal-conductivity.md)

[^R0581]: Chapter 7: thermomechanical principles - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 5, 6, 12, 19
