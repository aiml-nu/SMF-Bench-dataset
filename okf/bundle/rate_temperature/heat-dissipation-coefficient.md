---
type: Property
title: heat dissipation coefficient
description: Fraction of plastic work converted to heat, used in thermo-mechanical simulation.
tags: []
sources:
- id: R0055
  resource: /references/R0055.md
  title: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Fraction of plastic work converted to heat, used in thermo-mechanical simulation.

# Key facts

- A heat dissipation coefficient of 0.95 was used at medium and high strain rates, whereas lowering it to 0.8 still left unrealistic peak temperatures of about 1400 °C.[^R0055]

# Equations

- $\dot{Q}=\beta\,\sigma\,\dot{\varepsilon}$ — Heat generation rate from plastic work: beta is the fraction converted to heat, sigma is flow stress, and epsilon-dot is plastic strain rate.[^R0055]

# Related concepts

- [adiabatic shear band](/formability_failure/adiabatic-shear-band.md)
- [shear localization](/formability_failure/shear-localization.md)

[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 132, 133
