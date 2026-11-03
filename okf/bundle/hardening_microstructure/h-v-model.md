---
type: Model
title: H/V model
description: Empirical constitutive model combining strain hardening, strain rate sensitivity and temperature softening as multiplicative functions, with temperature-dependent blend of Hollomon and Voce hardening.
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

Empirical constitutive model combining strain hardening, strain rate sensitivity and temperature softening as multiplicative functions, with temperature-dependent blend of Hollomon and Voce hardening.

# Key facts

- The H/V model is built from three multiplicative functions for strain hardening, strain rate sensitivity and temperature softening.[^R0053]
- The temperature-dependent strain hardening is a linear combination of Hollomon and Voce laws, with the blend weight changing with current temperature relative to room temperature.[^R0053]
- Best-fit constants for dual-phase DP780 were reported, including Hollomon K = 1655 MPa and n = 0.213, and Voce A = 752.1 MPa, B = 0.265, C = 30.31.[^R0053]

# Equations

- $\sigma(\varepsilon,\dot{\varepsilon},T)=f(\varepsilon,T)\, g(\dot{\varepsilon})\, h(T)$ — Flow stress as product of strain hardening f, strain rate sensitivity g and temperature softening h[^R0053]
- $f(\varepsilon,T)=\alpha(T)\,K\varepsilon^{n}+(1-\alpha(T))\,A[1-\exp(-B\varepsilon)]^{C}$ — Temperature-dependent Hollomon-Voce hardening; K, n Hollomon constants; A, B, C Voce constants; alpha(T) temperature-dependent blend weight[^R0053]
- $g(\dot{\varepsilon})=\left(\dot{\varepsilon}/\dot{\varepsilon}_0\right)^{m}, \quad m=a+b\log\dot{\varepsilon}$ — Strain rate sensitivity term; m is the rate sensitivity exponent depending on logarithm of strain rate[^R0053]
- $h(T)=1-D\,(T-T_{RT})$ — Linear temperature softening; D softening coefficient, T current temperature, T_RT room temperature[^R0053]

# Related concepts

- [strain rate sensitivity](/rate_temperature/strain-rate-sensitivity.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [adiabatic flow stress](/rate_temperature/adiabatic-flow-stress.md)
- [dual phase steel](/hardening_microstructure/dual-phase-steel.md)

[^R0053]: Finite Element and Analytical Study of Plane Strain Draw-Bend Failure of Advanced High Strength Steels (2010), p. 1, 2
