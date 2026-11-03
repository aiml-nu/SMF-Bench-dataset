---
type: Model
title: H/V constitutive model
description: Empirical work hardening model combining Hollomon and Voce hardening with strain rate sensitivity and temperature softening terms.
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

Empirical work hardening model combining Hollomon and Voce hardening with strain rate sensitivity and temperature softening terms.

# Key facts

- The H/V model is built from three multiplicative functions for strain hardening, strain rate sensitivity and temperature softening.[^R0055]
- Strain hardening is a temperature-dependent linear combination of the Hollomon and Voce equations.[^R0055]

# Equations

- $\sigma=f(\varepsilon,T)\,g(\dot\varepsilon,\varepsilon)\,h(T)$ — Flow stress as product of hardening, rate sensitivity and temperature softening functions[^R0055]

# Related concepts

- [adiabatic deformation](/rate_temperature/adiabatic-deformation.md)
- [dual phase steel](/hardening_microstructure/dual-phase-steel.md)
- [strain rate sensitivity](/rate_temperature/strain-rate-sensitivity.md)

[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 105
