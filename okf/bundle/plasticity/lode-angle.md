---
type: Property
title: lode angle
description: Auxiliary stress invariant describing the position of the stress state on the octahedral plane; distinguishes tensile and compressive meridians.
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

Auxiliary stress invariant describing the position of the stress state on the octahedral plane; distinguishes tensile and compressive meridians.

# Key facts

- With principal stresses sorted so sigma_p1 >= sigma_p2 >= sigma_p3, the Lode angle lies in 0 to pi/3.[^R0077]
- Lode angle theta = 0 corresponds to the tensile meridian and theta = pi/3 to the compressive meridian.[^R0077]
- The Lode angle is undefined on the hydrostatic axis, so it is computed with atan2 to avoid division by zero.[^R0077]

# Equations

- $\cos(3\theta)=\frac{3\sqrt{3}}{2}\frac{J_3}{J_2^{3/2}}$ — Lode angle from third and second deviatoric stress invariants J3 and J2[^R0077]

# Related concepts

- [cauchy stress](/plasticity/cauchy-stress.md)
- [yield surface](/plasticity/yield-surface.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 225, 226
