---
type: Phenomenon
title: harmonic generation
description: Generation of integer multiples of an excitation frequency by nonlinear interaction, used to detect contact nonlinearity in ultrasonic testing.
tags:
- nonlinear ultrasound
- harmonics
- contact acoustic nonlinearity
- second harmonic
- third harmonic
- shear waves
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
Harmonic generation is the creation of integer multiples of the excitation frequency through nonlinear interaction. Distortion of an ultrasonic wave at a contact interface produces higher-order frequency components. It is the most common nonlinear ultrasonic phenomenon and is used to detect contact nonlinearity.

# Key facts

### Origin and target harmonics
- Higher harmonic generation arises from classical nonlinear elasticity or from contact acoustic nonlinearity [^R0025]
- For longitudinal waves the second harmonic is the main target [^R0025]
- For shear waves the third-order harmonic (3f) is the primary target, because the shear-interface interaction produces odd harmonics [^R0025]

### Conditions for maximum generation
- In the Richardson model, second-harmonic generation is most efficient at an intermediate ratio of applied stress to acoustic stress amplitude [^R0025]
- Harmonic generation is maximised when the dimensionless stress xi equals 0.5, regardless of incident amplitude and static friction coefficient [^R0025]

### Measurement limitations
- Harmonic components are generally at least 40 dB below the fundamental amplitude, so measurement and signal processing must be careful [^R0025]
- Third-order harmonic amplitude measured on a solid-air reflection (no contact) showed about 20% standard deviation, indicating it is largely inherent system nonlinearity noise [^R0025]

# Equations
- $\xi$: dimensionless stress; harmonic generation is maximised at $\xi = 0.5$ [^R0025]
- $3f$: third-order harmonic of excitation frequency $f$, the primary target for shear waves [^R0025]

# Practical guidance
- Expect harmonic components to be at least 40 dB below the fundamental and process signals carefully [^R0025]
- Account for system nonlinearity noise, since third-harmonic amplitude without contact shows about 20% standard deviation [^R0025]

# Related concepts

- [contact acoustic nonlinearity](/rate_temperature/contact-acoustic-nonlinearity.md)
- [nonlinear ultrasound](/testing_characterisation/nonlinear-ultrasound.md)
- [stick-slip motion at a frictional interface](/tribology/stick-slip-motion-at-a-frictional-interface.md)
- [high frequency nonlinear ultrasonic technique](/testing_characterisation/high-frequency-nonlinear-ultrasonic-technique.md)
- [dimensionless stress](/tribology/dimensionless-stress.md)
- [digitising voltage scale](/testing_characterisation/digitising-voltage-scale.md)

[^R0025]: Measuring Friction at an Interface Using Nonlinear Ultrasonic Response (2018), p. 46, 47, 101, 103, 109, 118, 123
