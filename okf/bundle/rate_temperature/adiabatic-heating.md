---
type: Phenomenon
title: adiabatic heating
description: Temperature rise from conversion of plastic work to heat, which softens the material and is modelled with the Taylor-Quinney coefficient.
tags: []
sources:
- id: R0043
  resource: /references/R0043.md
  title: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Temperature rise from conversion of plastic work to heat, which softens the material and is modelled with the Taylor-Quinney coefficient.

# Key facts

- Plastic work converted to heat raises the material temperature, which softens the material; this is the typical thermal dependency in forming simulations.[^R0043]
- The temperature rise is obtained by integrating the plastic work over the effective plastic strain, scaled by the Taylor-Quinney coefficient, divided by density and specific heat.[^R0043]

# Equations

- $T=T_{room}+\frac{\beta}{C_p\rho}\int_0^{\bar{\varepsilon}^p_{eff}}\sigma_p\,d\bar{\varepsilon}^p_{eff}$ — Temperature after plastic work; beta is the Taylor-Quinney coefficient (fraction of plastic work turned into heat), Cp specific heat at constant pressure, rho density, sigma_p plastic stress.[^R0043]

# Related concepts

- [taylor quinney coefficient](/hardening_microstructure/taylor-quinney-coefficient.md)
- [return mapping algorithm](/process_design_simulation/return-mapping-algorithm.md)

[^R0043]: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths (2020), p. 91
