---
type: Model
title: ramberg-osgood model
description: Nonlinear elastic model commonly used to represent plastic-like deformation of metals and ductile materials, with a stress exponent controlling the curve shape.
tags: []
sources:
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Nonlinear elastic model commonly used to represent plastic-like deformation of metals and ductile materials, with a stress exponent controlling the curve shape.

# Key facts

- Ramberg-Osgood can only represent plasticity under pure on-loading; it is an elastic model.[^R0077]
- Typical stainless steel values are E = 200 GPa, sigma0.2 = 600 GPa and n = 4.8 as stated in the source (sigma0.2 value as given).[^R0077]
- The reference strain is commonly 0.002, so the reference stress is the 0.2% offset yield strength.[^R0077]

# Equations

- $\varepsilon=\frac{\sigma}{E}+\varepsilon_{ref}\left(\frac{\sigma}{\sigma_{ref}}\right)^{n}$ — Ramberg-Osgood uniaxial stress-strain law; E initial Young's modulus, sigma_ref reference stress, n stress exponent[^R0077]

# Related concepts

- [green-lagrange strain](/plasticity/green-lagrange-strain.md)
- [yield strength](/plasticity/yield-strength.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 247
