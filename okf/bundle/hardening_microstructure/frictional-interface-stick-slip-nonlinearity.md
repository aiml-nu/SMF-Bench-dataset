---
type: Phenomenon
title: frictional interface stick-slip nonlinearity
description: At a frictional interface under high-power shear ultrasound, alternating stick and slip distorts the wave and generates odd harmonics.
tags: []
sources:
- id: R0025
  resource: /references/R0025.md
  title: Measuring Friction at an Interface Using Nonlinear Ultrasonic Response
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

At a frictional interface under high-power shear ultrasound, alternating stick and slip distorts the wave and generates odd harmonics.

# Key facts

- A critical time for switching from stick to slip occurs when the ultrasonic shear stress magnitude equals the friction stress mu times sigma; harmonics arise from the resulting clipped waveform.[^R0025]
- Only odd harmonics (third, fifth, seventh) appear in the spectrum of the distorted reflected and transmitted waves; no even harmonics are generated.[^R0025]
- Example parameters: 1 MHz shear wave, 5 nm amplitude, 0.3 MPa contact pressure, friction coefficient 0.5 gave the stick-slip interaction in the analytical study.[^R0025]
- Friction energy dissipation is maximal near dimensionless stress xi about 0.4; the numerical model conserved energy between incident, reflected, transmitted and dissipated parts.[^R0025]

# Equations

- $\xi=\frac{\mu\sigma}{G k A_0}$ — Dimensionless stress: ratio of friction stress mu*sigma to the peak ultrasonic shear stress G k A_0; xi=0 frictionless, xi>=1 stick, 0<xi<1 stick-slip[^R0025]
- $G k A_0|\cos(\omega t_c)|=\mu\sigma$ — Critical time t_c when stick-slip switching occurs; G shear modulus, k wavenumber, A_0 displacement amplitude, mu friction coefficient, sigma contact pressure, omega angular frequency[^R0025]

# Related concepts

- [coulomb friction](/tribology/coulomb-friction.md)
- [third harmonic generation](/testing_characterisation/third-harmonic-generation.md)
- [dimensionless stress](/tribology/dimensionless-stress.md)

[^R0025]: Measuring Friction at an Interface Using Nonlinear Ultrasonic Response (2018), p. 73, 74, 77, 87, 89
