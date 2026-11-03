---
type: Model
title: elastoplastic constitutive equations for roll forming strip
description: Stress-strain relations used in roll forming simulation assuming plane stress with sigma_z negligible, applied with strain hardening rate H.
tags: []
sources:
- id: R0491
  resource: /references/R0491.md
  title: Roll Forming Handbook
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Stress-strain relations used in roll forming simulation assuming plane stress with sigma_z negligible, applied with strain hardening rate H.

# Key facts

- The x and y directions are assumed to coincide with principal stress and strain axes, and the thickness stress sigma_z is neglected.[^R0491]
- Elastic stress increments follow from Young's modulus E and Poisson's ratio nu; plastic behaviour uses strain hardening rate H.[^R0491]

# Equations

- $d\sigma_x=\frac{(d\varepsilon_x+\nu\, d\varepsilon_y)E}{1-\nu^2},\quad d\sigma_y=\frac{(\nu\, d\varepsilon_x+d\varepsilon_y)E}{1-\nu^2}$ — Elastic stress increments; E is Young's modulus, nu is Poisson's ratio[^R0491]
- $P=\frac{2H\bar\sigma^2}{9(E-H)},\quad Q=R+2(1-\nu^2)P$ — Elastoplastic coefficients; H is strain hardening rate, sigma-bar is equivalent stress[^R0491]

# Related concepts

- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [power of deformation](/process_design_simulation/power-of-deformation.md)

[^R0491]: Roll Forming Handbook (2005), p. 165, 166
