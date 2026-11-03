---
type: Model
title: norton creep law
description: Norton law is a power-law secondary creep model relating creep strain rate to effective stress raised to a stress exponent, with an Arrhenius temperature factor.
tags:
- creep
- norton law
- power law
- stress exponent
- secondary creep
- sheet metal
aliases:
- norton law
sources:
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Norton law is a power-law steady-state (secondary) creep model in which the creep strain rate scales with the effective stress raised to a stress exponent n, multiplied by an Arrhenius temperature factor. It is a deviatoric creep model. The coefficient A_N depends on n, so conversion to a reference-stress form is needed when using it.

# Key facts

### Range of validity
- Normally valid at intermediate to high stress and at absolute temperatures with T/Tm above 0.5, where Tm is melting temperature [^R0077]

### Parameters
- Stress exponent n is dimensionless; A is the creep rate coefficient in 1/s [^R0077]
- Creep rate is a power of the equivalent stress [^R0077]

### Reference-stress form
- Reference stress sigma_ref can be set to the implicit stress unit so that A equals A_N numerically [^R0077]
- Creep data given as the stress giving a creep rate of 1e-7 per hour (sigma_c7) can be entered by setting the reference stress to sigma_c7 and the rate coefficient to 1e-7 per hour [^R0077]
- Worked example: carbon steel with sigma_c7 = 70 MPa and n = 4.5 equals A_N = 4.98e-16 in MPa and hours; both descriptions give the same material [^R0077]

# Equations
- Norton creep rate: $\dot{\varepsilon}^{cr}=A\left(\frac{\sigma_e}{\sigma_{ref}}\right)^n e^{-Q/(RT)}\,n_D$ [^R0077], where $A$ is the rate coefficient, $\sigma_e$ the effective stress, $\sigma_{ref}$ the reference stress, $n$ the stress exponent, $Q$ the activation energy (J/mol), $R$ the gas constant, $T$ the absolute temperature, and $n_D$ the deviatoric direction tensor
- Norton creep law (reference-stress-free form): $\dot{\varepsilon}_{cr}=A_N\sigma_e^{\,n}$ [^R0077], where $A_N$ is the coefficient, $\sigma_e$ the equivalent stress, and $n$ the stress exponent

# Practical guidance
- Enter creep data given as a stress for a reference creep rate (such as sigma_c7 at 1e-7 per hour) by setting the reference stress to that stress and the rate coefficient to that rate [^R0077]
- Because A_N's dimensions depend on n, state the stress and time units used when quoting A_N, as in the MPa and hours example [^R0077]

# Related concepts

- [creep](/rate_temperature/creep.md)
- [norton-bailey law](/rate_temperature/norton-bailey-law.md)
- [garofalo law](/rate_temperature/garofalo-law.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 327, 328, 335, 336
