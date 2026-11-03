---
type: Test Method
title: modified Crussard-Jaoul analysis
description: Analysis of tensile true stress-strain data using the Swift equation to identify distinct strain hardening stages via the strain hardening exponent.
tags: []
sources:
- id: R0372
  resource: /references/R0372.md
  title: Strain Hardening Behavior of Ultrafine-Grained Cu by Analyzing the Tensile Stress-Strain Curve
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Analysis of tensile true stress-strain data using the Swift equation to identify distinct strain hardening stages via the strain hardening exponent.

# Key facts

- The modified Crussard-Jaoul analysis is more sensitive to microstructure than Hollomon or Ludwik-based analyses and can distinguish hardening stages of Al, Cu and steels.[^R0372]
- Plotting ln(d sigma/d epsilon) against ln sigma gives a slope of (1 - m), where m is the strain hardening exponent.[^R0372]

# Equations

- $\varepsilon = \varepsilon_0 + c\sigma^{m}$ — Swift equation: true strain epsilon versus true stress sigma, with initial strain epsilon_0, material constant c and strain hardening exponent m[^R0372]
- $\ln\left(\frac{d\sigma}{d\varepsilon}\right)=(1-m)\ln\sigma-\ln(cm)$ — Differentiated logarithmic form used for the modified Crussard-Jaoul analysis; slope equals 1 - m[^R0372]

# Related concepts

- [strain hardening exponent](/hardening_microstructure/strain-hardening-exponent.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)

[^R0372]: Strain Hardening Behavior of Ultrafine-Grained Cu by Analyzing the Tensile Stress-Strain Curve (2008), p. 1, 2
