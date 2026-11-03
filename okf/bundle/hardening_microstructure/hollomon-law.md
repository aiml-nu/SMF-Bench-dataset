---
type: Model
title: hollomon law
description: Hollomon law is a two-constant power-law hardening model relating true stress to true (effective plastic) strain, fitted from tensile test data.
tags:
- hardening
- power-law
- flow stress
- tensile test
- strain hardening exponent
sources:
- id: R0326
  resource: /references/R0326.md
  title: The Application of Flow Stress Model to Sheet Metal Forming Simulation
- id: R0513
  resource: /references/R0513.md
  title: The effect of process and geometric parameters on longitudinal edge strain and product defects in cold roll forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Hollomon law is a power-law hardening model with two constants that describes true stress as a function of true or effective plastic strain. It is fitted to tensile test data, typically over the pre-necking range. Its extrapolation beyond necking depends strongly on which part of the curve is used for fitting.

# Key facts

### Fitting basis
- The model is fitted to the averaged true stress versus effective plastic strain curve of each material [^R0513].
- Fitting the Hollomon law to only the tail half of the tensile data gave a better fit than using the entire data set for all steels tested [^R0326].
- The entire curve, including initial yield, is reported as extrapolating poorly when used for fitting [^R0326].
- Using the tail half of tensile data with Hollomon fitting was judged a better basis for predicting flow stress beyond necking [^R0326].

### Constants
- The two constants are the strength coefficient K (or k) and the strain-hardening exponent n [^R0326][^R0513].

# Equations
- $\sigma = K \varepsilon^{n}$, where $\sigma$ is true stress, $K$ is the strength coefficient, $\varepsilon$ is true strain, and $n$ is the strain-hardening exponent [^R0326].
- $\sigma = k\varepsilon_{eps}^{\,n}$, where $\sigma$ is true stress, $k$ is the strength coefficient, $n$ is the hardening exponent, and $\varepsilon_{eps}$ is effective plastic strain [^R0513].

# Related concepts

- [flow stress model](/plasticity/flow-stress-model.md)
- [swift law](/hardening_microstructure/swift-law.md)
- [strain hardening exponent](/hardening_microstructure/strain-hardening-exponent.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)

[^R0326]: The Application of Flow Stress Model to Sheet Metal Forming Simulation (2010), p. 3
[^R0513]: The effect of process and geometric parameters on longitudinal edge strain and product defects in cold roll forming (2017), p. 3
