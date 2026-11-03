---
type: Model
title: adiabatic flow stress
description: Flow stress evaluated with a temperature increment from plastic work so that thermo-mechanical effects can be used in isothermal standard FE codes.
tags: []
sources:
- id: R0053
  resource: /references/R0053.md
  title: Finite Element and Analytical Study of Plane Strain Draw-Bend Failure of Advanced High Strength Steels
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Flow stress evaluated with a temperature increment from plastic work so that thermo-mechanical effects can be used in isothermal standard FE codes.

# Key facts

- For high rates, an adiabatic constitutive equation is used in standard isothermal FE analysis to approximate the full thermo-mechanical solution, because fully coupled thermo-mechanical models are computationally intensive and commercial sheet-forming codes usually lack that capability.[^R0053]
- The temperature increment is obtained by integrating the plastic work term over the strain history, using density 7.9 g/cm3, specific heat 0.45 J/(g K) and a Taylor-Quinney type fraction of 0.9 for the steel studied.[^R0053]

# Equations

- $\sigma_{adiabatic}=\sigma(\varepsilon,\dot{\varepsilon},T_0+\Delta T)$ — Flow stress at strain, strain rate and temperature raised by the adiabatic temperature increment from plastic work[^R0053]
- $\Delta T=\frac{\eta}{\rho C_p}\int_0^{\varepsilon}\sigma\, d\varepsilon$ — Adiabatic temperature rise; eta is fraction of plastic work converted to heat (0.9), rho density, Cp specific heat, sigma flow stress, epsilon strain[^R0053]

# Related concepts

- [thermally-assisted localization](/rate_temperature/thermally-assisted-localization.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [temperature softening](/rate_temperature/temperature-softening.md)

[^R0053]: Finite Element and Analytical Study of Plane Strain Draw-Bend Failure of Advanced High Strength Steels (2010), p. 2
