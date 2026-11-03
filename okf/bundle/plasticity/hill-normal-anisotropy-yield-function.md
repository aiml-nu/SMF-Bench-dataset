---
type: Model
title: Hill normal anisotropy yield function
description: Hill 1948 plane-stress yield function for normally anisotropic sheet, using the averaged r-value, used to derive stress and strain relations for the FLC.
tags: []
sources:
- id: R0303
  resource: /references/R0303.md
  title: Path independent forming limits in strain and stress spaces
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Hill 1948 plane-stress yield function for normally anisotropic sheet, using the averaged r-value, used to derive stress and strain relations for the FLC.

# Key facts

- The derivation of stress-based FLC uses Hill's 1948 yield function for normal anisotropy under plane stress with averaged r-value.[^R0303]

# Equations

- $\bar{\sigma}=\sqrt{\sigma_1^2+\sigma_2^2-\frac{2r}{1+r}\sigma_1\sigma_2}$ — Hill 1948 equivalent stress for plane stress with normal anisotropy; r is the averaged Lankford r-value, sigma_1 and sigma_2 principal stresses.[^R0303]

# Related concepts

- [stress-based forming limit curve](/formability_failure/stress-based-forming-limit-curve.md)
- [effective plastic strain](/hardening_microstructure/effective-plastic-strain.md)
- [r-value](/plasticity/r-value.md)

[^R0303]: Path independent forming limits in strain and stress spaces (2012), p. 4
