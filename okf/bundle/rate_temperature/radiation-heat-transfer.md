---
type: Phenomenon
title: radiation heat transfer
description: Heat loss from hot free surfaces proportional to the difference of fourth powers of absolute temperatures.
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

Heat loss from hot free surfaces proportional to the difference of fourth powers of absolute temperatures.

# Key facts

- At high temperature free surfaces lose heat by radiation, modeled with flux proportional to emissivity times the Stefan constant times the difference of T to the fourth power and the outside temperature to the fourth power.[^R0581]
- Convective heat exchange with a surrounding fluid or contacting body is approximated as flux proportional to the temperature difference with a heat transfer coefficient alpha.[^R0581]

# Equations

- $-k\frac{\partial T}{\partial n} = \varepsilon_r \sigma_r (T^4 - T_{ext}^4)$ — Radiation boundary condition; epsilon_r emissivity, sigma_r Stefan constant, T surface temperature, T_ext outside temperature[^R0581]
- $q_n = \alpha (T - T_{ext})$ — Convective/contact boundary condition; alpha heat transfer coefficient[^R0581]

# Related concepts

- [heat equation](/rate_temperature/heat-equation.md)
- [thermal conductivity](/rate_temperature/thermal-conductivity.md)

[^R0581]: Chapter 7: thermomechanical principles - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 6
