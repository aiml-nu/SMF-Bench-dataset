---
type: Model
title: Swift-Voce hardening
description: A combined Swift-Voce isotropic hardening rule expressed in plastic work, combining a power-law term and a saturation term.
tags: []
sources:
- id: R0046
  resource: /references/R0046.md
  title: An Evolutionary Yield Function Model Based on Plastic Work and Non-Associated Flow Rule
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

A combined Swift-Voce isotropic hardening rule expressed in plastic work, combining a power-law term and a saturation term.

# Key facts

- The combined Swift-Voce rule uses five coefficients and describes full isotropic (non-translating) expansion of the yield surface with plastic work as the hardening variable.[^R0046]
- Calibrated hardening coefficients were K=820.91 MPa, omega0=0.1690 MPa, n=0.0441, A=182.77 MPa, c=0.0114 per MPa for Q&P 980 steel, and quite different values for niobium.[^R0046]

# Equations

- $\sigma_y = K_\omega [k_\omega(\omega+\omega_0)]^{n_\omega} + A_\omega(1-e^{-c_\omega \omega})$ — Effective yield stress vs plastic work; K, n are power-law terms, A, c are saturation terms, omega0 offset, k=1/MPa normalization[^R0046]

# Related concepts

- [plastic work](/hardening_microstructure/plastic-work.md)
- [isotropic hardening](/hardening_microstructure/isotropic-hardening.md)

[^R0046]: An Evolutionary Yield Function Model Based on Plastic Work and Non-Associated Flow Rule (2019), p. 15
