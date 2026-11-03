---
type: Model
title: bending strain
description: Bending strain is the through-thickness longitudinal strain in a bent sheet, varying linearly from zero at the neutral axis to a maximum at the outer surfaces.
tags:
- bending
- strain
- sheet metal
- neutral axis
- bend radius
sources:
- id: R0151
  resource: /references/R0151.md
  title: Sheet Metal Forming (2.810 lecture 6)
- id: R0563
  resource: /references/R0563.md
  title: 6 Bending of sheet - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Bending strain is the longitudinal strain in a sheet bent about a radius. It varies linearly through the thickness, being zero at the neutral (middle) surface and largest at the outer surfaces. Its magnitude grows as the bend radius becomes small relative to the sheet thickness.

# Key facts

### Distribution
- Strain at distance y from the neutral axis (middle surface) equals y divided by the bend radius of curvature, so strain grows linearly toward the surfaces [^R0151] [^R0563]
- The strain distribution through the thickness is approximately linear for bend radii large compared with thickness, typically above three to four times the thickness [^R0563]

### Total fibre strain
- Total axial fibre strain is the sum of the membrane strain at the middle surface and the bending strain [^R0563]

### Effect of bend radius
- Maximum surface strain in bending is approximately one over (2R/h + 1), where R is the inner bend radius and h the sheet thickness, so a smaller bend radius relative to thickness gives a larger strain [^R0151]

# Equations
- $\varepsilon = \frac{y}{\rho}$, strain at distance $y$ from the neutral axis for bend radius $\rho$ (where $y$ is distance from the neutral axis and $\rho$ the radius of curvature) [^R0151]
- $\varepsilon_{max} = \frac{h/2}{R+h/2} = \frac{1}{2R/h + 1}$, maximum surface strain for inner bend radius $R$ and sheet thickness $h$ [^R0151]
- $\varepsilon_1 = \varepsilon_a + \varepsilon_b$, $\varepsilon_b \approx y/\rho$, where $\varepsilon_1$ is total axial strain, $\varepsilon_a$ membrane strain, $\varepsilon_b$ bending strain, $y$ distance from the middle surface and $\rho$ the radius of curvature [^R0563]

# Practical guidance
- Smaller bend radius relative to thickness produces larger surface strain, so the bend radius-to-thickness ratio governs the strain level [^R0151]

# Related concepts

- [neutral axis](/plasticity/neutral-axis.md)
- [springback](/springback_residual/springback.md)
- [bend radius](/springback_residual/bend-radius.md)
- [plane strain bending](/plasticity/plane-strain-bending.md)
- [membrane strain](/formability_failure/membrane-strain.md)
- [bend ratio](/springback_residual/bend-radius-to-thickness-ratio.md)

[^R0151]: Sheet Metal Forming (2.810 lecture 6) (2015), p. 40
[^R0563]: 6 Bending of sheet - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 2
