---
type: Model
title: yield pressure of spherical shell
description: Internal pressure at onset of yield in a pressurised sphere based on Tresca criterion, and the splitting pressure from tensile instability.
tags: []
sources:
- id: R0351
  resource: /references/R0351.md
  title: Optimizing Blank Geometry for Die-less Hydroforming of Spherical Parts
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Internal pressure at onset of yield in a pressurised sphere based on Tresca criterion, and the splitting pressure from tensile instability.

# Key facts

- Tensile instability (dp = 0) defines the splitting pressure of the shell, which depends on sheet thickness, sphere radius, strength coefficient and strain hardening exponent.[^R0351]
- For the 400 mm sphere with meridional blank, required forming pressure was 1.66 MPa and maximum forming pressure 3.61 MPa.[^R0351]

# Equations

- $p_s = \frac{2t}{r}\sigma_s$ — initial yield pressure from Tresca criterion; t sheet thickness, r sphere radius, sigma_s yield strength[^R0351]
- $p_{\max} = \frac{2t}{r}K\left(\frac{2}{\sqrt{3}}\right)^{n+1}\left(\frac{n}{e}\right)^{n}$ — splitting (maximum) pressure at tensile instability; t thickness, r radius, K strength coefficient, n strain hardening exponent, e base of natural logarithm[^R0351]
- $\sigma = \frac{pr}{2t}$ — membrane stress in a thin pressurised sphere; p internal pressure, r radius, t wall thickness[^R0351]

# Related concepts

- [die-less hydroforming](/tooling_equipment/die-less-hydroforming.md)
- [strain hardening exponent](/hardening_microstructure/strain-hardening-exponent.md)
- [tresca yield criterion](/plasticity/tresca-yield-criterion.md)

[^R0351]: Optimizing Blank Geometry for Die-less Hydroforming of Spherical Parts (2025), p. 3, 4
