---
type: Model
title: localization condition
description: Criterion for the onset of plastic flow localization (band formation) based on the critical hardening rate, depending on constitutive non-normality and stress state.
tags: []
sources:
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Criterion for the onset of plastic flow localization (band formation) based on the critical hardening rate, depending on constitutive non-normality and stress state.

# Key facts

- When flow is normal (no non-normality) the critical hardening rate for localization is non-positive for all stress states and vanishes when the axisymmetric-type stress parameter equals minus the sum of the two flow parameters divided by three.[^R0455]
- When non-normality is present, the critical hardening rate can be positive for some deformation states, which allows localization with a positive hardening rate.[^R0455]
- For plane strain with the vertex model and a small strength differential effect, the critical hardening rate is about 0.05 times the flow stress (about 42.6 MPa for a 1400 MPa flow stress in steel), compared with values from the classical Prandtl-Reuss model that differ little for axisymmetric states.[^R0455]

# Equations

- $h_{crit}=\frac{(1+\nu)^2}{24(1-\nu)}(SD)^2G+\frac{1+\nu}{\sqrt{3}}(SD)\sigma_e$ — Critical hardening rate for plane strain localization with small strength differential effect; SD is the strength differential parameter, G the shear modulus, nu Poisson's ratio, sigma_e the effective stress.[^R0455]

# Related concepts

- [vertex yield model](/plasticity/vertex-yield-model.md)
- [strength differential effect](/plasticity/strength-differential-effect.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [plane strain](/plasticity/plane-strain.md)

[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 255, 256
