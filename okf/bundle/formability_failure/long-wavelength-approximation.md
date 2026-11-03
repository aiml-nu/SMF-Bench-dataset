---
type: Model
title: long-wavelength approximation
description: Assumes uniform uniaxial stress over each cross-section of a bar with a long-wavelength geometric nonuniformity; used to analyse neck growth.
tags: []
sources:
- id: R0418
  resource: /references/R0418.md
  title: Influence of strain-rate sensitivity on necking under uniaxial tension
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Assumes uniform uniaxial stress over each cross-section of a bar with a long-wavelength geometric nonuniformity; used to analyse neck growth.

# Key facts

- The long-wavelength approximation is accurate when the nonuniformity wavelength is larger than about 2pi times the bar radius (dimensionless wavenumber below 1); shorter wavelengths grow much more slowly and three-dimensional effects matter.[^R0418]
- The long-wavelength approximation likely underestimates the uniform straining attainable before necking because three-dimensional stress effects develop as the neck grows.[^R0418]
- Linearized long-wavelength analyses using the transition criteria h equal zero or a equal zero fail to capture the strong strain-rate dependence of necking strain.[^R0418]

# Equations

- $\sigma = K \varepsilon^{N} \dot{\varepsilon}^{m}$ — Constitutive law: true stress sigma with constant K, strain hardening exponent N, strain-rate hardening exponent m, true strain epsilon and strain rate dot epsilon.[^R0418]
- $\varepsilon_c^{*} \approx N - \frac{\text{}}{}\,m\ln(\ldots)$ — Asymptotic approximation for the critical uniform strain at small m, which scales with the square root of the imperfection size; the exact coefficient is in the text.[^R0418]

# Related concepts

- [necking](/formability_failure/necking.md)
- [strain rate sensitivity](/rate_temperature/strain-rate-sensitivity.md)
- [linearized stability analysis](/formability_failure/linearized-stability-analysis.md)

[^R0418]: Influence of strain-rate sensitivity on necking under uniaxial tension (1977), p. 2, 3, 4, 5, 6, 8
