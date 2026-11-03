---
type: Property
title: work-hardening exponent
description: The strain-hardening exponent n, from the power-law flow curve, measures how a metal hardens with strain and influences necking and stretchability, though its value depends on the strain range considered.
tags:
- work hardening
- strain hardening exponent
- n-value
- flow curve
- formability
- tensile test
sources:
- id: R0448
  resource: /references/R0448.md
  title: Global vs Local Formability (AHSS Application Guidelines)
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The work hardening exponent n is the index in the empirical power-law flow curve relating flow stress to plastic strain. It is commonly obtained from tensile testing as a measure of global formability. Its influence on necking and stretchability depends on the strain range over which it is evaluated.

# Key facts

### Definition and measurement
- The n-value is one of the measures of global formability determined from a tensile test. [^R0448]
- The strain-hardening index n in the power-law relation controls necking strain and stretchability, and varies with strain range. [^R0455]

### Strain-range dependence
- A single averaged n value may not describe work hardening over the whole strain range. [^R0455]
- n derived over a small strain interval (n*, two-point method) is reported to better predict instability and punch-stretching limit. [^R0455]
- Stress-strain curves for different materials and deformation modes differ considerably, so one n value often cannot represent work hardening over the full measured strain range. [^R0455]

### Effect on forming processes
- In pure deep drawing the n value has little effect on the limiting drawing ratio. [^R0455]
- In pressing, both n and r are important. [^R0455]

# Equations
- Empirical flow curve: $\bar{\sigma}=K\bar{\varepsilon}^{n}$, where $\bar{\sigma}$ is the generalized stress, $\bar{\varepsilon}$ is the generalized strain, $K$ is the strength constant and $n$ is the work-hardening index. [^R0455]

# Related concepts

- [global formability](/formability_failure/global-formability.md)
- [punch stretchability](/formability_failure/punch-stretchability.md)
- [necking](/formability_failure/necking.md)
- [normal anisotropy](/plasticity/normal-anisotropy.md)

[^R0448]: Global vs Local Formability (AHSS Application Guidelines) (2021), p. 4
[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 39, 66, 67
