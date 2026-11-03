---
type: Model
title: bending moment and curvature relation
description: Elastic moment-curvature relation used to compute springback as the change in curvature after unloading.
tags: []
sources:
- id: R0399
  resource: /references/R0399.md
  title: Springback Analysis in Sheet Metal Forming Using Modified Ludwik Stress-Strain Relation
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Elastic moment-curvature relation used to compute springback as the change in curvature after unloading.

# Key facts

- During elastic unloading the moment per unit width changes with curvature with slope 2E(t/2)^3 / (3(1-nu^2)), which sets the elastic recovery of curvature.[^R0399]
- Springback change in curvature equals the maximum bending moment divided by the unloading slope of the moment-curvature curve.[^R0399]

# Equations

- $\frac{1}{R_o}-\frac{1}{R_f}=\frac{M_{max}}{\partial M_E/\partial(1/R)},\qquad \frac{\partial M_E}{\partial(1/R)}=\frac{2E(t/2)^3}{3(1-\nu^2)}$ — Change in curvature from die to final shape equals maximum moment over elastic unloading stiffness; Mmax maximum bending moment per unit width, E Young's modulus, t thickness, nu Poisson's ratio.[^R0399]

# Related concepts

- [springback](/springback_residual/springback.md)
- [springback ratio](/springback_residual/springback-ratio.md)
- [modified ludwik stress-strain relation](/hardening_microstructure/modified-ludwik-stress-strain-relation.md)

[^R0399]: Springback Analysis in Sheet Metal Forming Using Modified Ludwik Stress-Strain Relation (2013), p. 3, 5
