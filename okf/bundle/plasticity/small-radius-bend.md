---
type: Phenomenon
title: small radius bend
description: Bending with radius comparable to thickness, where through-thickness stress and strain reversal must be included.
tags: []
sources:
- id: R0563
  resource: /references/R0563.md
  title: 6 Bending of sheet - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Bending with radius comparable to thickness, where through-thickness stress and strain reversal must be included.

# Key facts

- Strain in an inner fibre reverses from compression to extension when the bend ratio is small, with minimum length at radius sqrt(R R0).[^R0563]
- At inner surface for bend ratio 2/3 the axial strain is about -1.4, versus -0.75 from the simple linear analysis.[^R0563]
- Through-thickness stress is not zero in small radius bends and must be included.[^R0563]

# Equations

- $\sigma_3 = -S\ln(R_0/r)$ — Through-thickness stress in tensile bending region (Tresca); R0 outer radius, r radius of point.[^R0563]

# Related concepts

- [bend ratio](/springback_residual/bend-radius-to-thickness-ratio.md)
- [bending strain](/plasticity/bending-strain.md)

[^R0563]: 6 Bending of sheet - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 16, 17, 18
