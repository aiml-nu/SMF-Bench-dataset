---
type: Model
title: swift law
description: Hardening law with three constants (K, initial strain, n) that is better than Hollomon for the full tensile curve of mild steel but deviates for high strength steels.
tags: []
sources:
- id: R0326
  resource: /references/R0326.md
  title: The Application of Flow Stress Model to Sheet Metal Forming Simulation
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Hardening law with three constants (K, initial strain, n) that is better than Hollomon for the full tensile curve of mild steel but deviates for high strength steels.

# Key facts

- The Swift law has three constants: strength coefficient K, strain-hardening exponent n and initial strain epsilon0, fitted to true stress-strain data before necking.[^R0326]
- The Swift fit agreed well with tensile data for 270 MPa mild steel, but its discrepancy with experiment grew with increasing steel strength grade.[^R0326]

# Equations

- $\sigma = K(\varepsilon_0 + \varepsilon)^{n}$ — True stress sigma equals strength coefficient K times (initial strain epsilon0 plus true strain epsilon) raised to exponent n.[^R0326]

# Related concepts

- [flow stress model](/plasticity/flow-stress-model.md)
- [hollomon law](/hardening_microstructure/hollomon-law.md)
- [strain hardening exponent](/hardening_microstructure/strain-hardening-exponent.md)

[^R0326]: The Application of Flow Stress Model to Sheet Metal Forming Simulation (2010), p. 2, 3
