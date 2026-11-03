---
type: Model
title: thermoelasticity
description: Thermodynamic free-energy framework giving Hooke law with a thermal dilatation pressure term.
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

Thermodynamic free-energy framework giving Hooke law with a thermal dilatation pressure term.

# Key facts

- Using a quadratic free energy in strain and temperature difference, the stress equals the Hooke law stress plus an isotropic pressure term proportional to the thermal expansion coefficient and temperature change.[^R0581]
- In the thermoelastic heat equation the coupling term -(3 lambda + 2 mu) T alpha theta-dot represents work by the pressure forces.[^R0581]

# Equations

- $\sigma = [\lambda\theta - (3\lambda+2\mu)\alpha(T-T_0)]\mathbf{1} + 2\mu\varepsilon$ — Thermoelastic stress; lambda, mu Lame constants, theta trace of strain, alpha thermal dilatation coefficient, T0 reference temperature[^R0581]

# Related concepts

- [thermal expansion](/rate_temperature/thermal-expansion.md)
- [heat equation](/rate_temperature/heat-equation.md)
- [hookes law](/plasticity/hookes-law.md)

[^R0581]: Chapter 7: thermomechanical principles - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 13, 14
