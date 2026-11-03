---
type: Equation
title: clausius-duhem inequality
description: The Clausius-Duhem inequality is the local form of the second law of thermodynamics, requiring nonnegative entropy production or dissipation rate used to restrict constitutive models.
tags:
- thermodynamics
- clausius-duhem
- dissipation
- constitutive
- plasticity
- second-law
sources:
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
- id: R0581
  resource: /references/R0581.md
  title: 'Chapter 7: thermomechanical principles - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Clausius-Duhem inequality is the local form of the second law of thermodynamics. It requires that entropy production, or equivalently the rate of dissipation, is non-negative. It is used to derive constitutive restrictions for plasticity and damage. [^R0407][^R0581]

# Key facts

### Free energy and stress
- Written in the actual configuration, the Clausius-Duhem inequality implies that the free energy density is potential for the stress tensor. [^R0407]

### Dissipation and internal variables
- The dissipation inequality reduces to a form where the sum of thermodynamic forces times rates of internal variables is non-negative. [^R0407]

### Heat conduction
- The second law requires the entropy production rate to be nonnegative, and this forces heat flux to be opposite to the temperature gradient for positive conductivity. [^R0581]

### Viscoplasticity
- For viscoplastic materials the dissipation inequality requires the stress times plastic strain rate to be nonnegative. [^R0581]

# Equations
- Spatial form: $\mathbf{T}:\dot{\mathbf{F}}\mathbf{F}^{-1}-\dot{\psi}\geq 0$, where $\mathbf{T}$ is the Cauchy stress, $\dot{\mathbf{F}}$ the deformation gradient rate, $\mathbf{F}$ the deformation gradient and $\dot{\psi}$ the rate of free energy density. [^R0407]
- Entropy form: $\rho\left(\frac{d\psi}{dt} + s\frac{dT}{dt}\right) \cdot(-1) + \sigma:\dot{\varepsilon} - \frac{\mathbf{q}\cdot\nabla T}{T} \ge 0$, where $\psi$ is the free energy, $s$ the entropy, $\rho$ the density, $\sigma$ the stress, $\dot{\varepsilon}$ the strain rate, $\mathbf{q}$ the heat flux, $\nabla T$ the temperature gradient and $T$ the temperature. [^R0581]

# Practical guidance
- Use the inequality to restrict constitutive models so that dissipation is non-negative, for example by requiring heat flux to oppose the temperature gradient for positive conductivity. [^R0581]

# Related concepts

- [continuum damage mechanics](/formability_failure/continuum-damage-mechanics.md)
- [plastic deformation gradient multiplicative decomposition](/plasticity/plastic-deformation-gradient-multiplicative-decomposition.md)
- [heat equation](/rate_temperature/heat-equation.md)
- [fourier law](/rate_temperature/fourier-law.md)

[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 331, 333
[^R0581]: Chapter 7: thermomechanical principles - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 10, 11, 12, 16
