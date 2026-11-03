---
type: Property
title: springback factor
description: Springback factor K is a dimensionless ratio of initial to final bend angle (or radii) that quantifies how much a sheet metal bend springs back after forming.
tags:
- springback
- bending
- sheet metal
- dimensionless ratio
- bend radius
- bend angle
sources:
- id: R0397
  resource: /references/R0397.md
  title: Springback Analysis in Bending Through Finite Element Method Based Artificial Neural Networks
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The springback factor is a dimensionless measure K of springback, defined from the initial and final bend angles and radii together with the sheet thickness t. It is described as the ratio of the bending angle to the bent angle, which equals the ratio of the actual bend radius to the bending radius. The neutral-axis arc length is assumed to remain unchanged in the bent region during the springback calculation.[^R0397][^R0403]

# Key facts

### Definition and assumptions
- The springback factor K relates initial bend geometry (initial radius Ri, die angle) and final geometry (final radius Rf, part angle) with sheet thickness t.[^R0397]
- The neutral-axis arc length is assumed to remain unchanged in the bent region during springback calculation.[^R0397]
- The springback factor is the ratio of bending angle to bent angle, equal to the ratio of actual bend radius to bending radius.[^R0403]

### Numerical examples and relations
- A 90 degree bending angle that springs back 2 degrees gives a springback factor of about 1.022.[^R0403]
- The actual bend radius equals the springback factor times the bending radius.[^R0403]

# Equations
- Springback factor as ratio of die (initial) angle to part (final) angle, equivalently ratio of mid-thickness radii: $K = \frac{\alpha_i}{\alpha_f} = \frac{R_i + t/2}{R_f + t/2}$, where $\alpha_i$ is the die bend angle, $\alpha_f$ the part angle, $R_i$ and $R_f$ the initial and final radii, and $t$ the sheet thickness.[^R0397]
- Dimensionless springback factor as ratio of bending angle to bent angle: $S_f = \frac{\text{bending angle}}{\text{bent angle}} = \frac{\text{actual bend radius}}{\text{bending radius}}$, where $S_f$ is the springback factor.[^R0403]
- Neutral-axis arc length relation: the printed equation in the source is garbled and is not reproduced here.[^R0397]

Note: the sources define the factor with slightly different normalizations (die/part angle ratio with mid-thickness radii in one source, bending angle over bent angle in another); both are retained above.

# Related concepts

- [springback](/springback_residual/springback.md)
- [bend radius](/springback_residual/bend-radius.md)

[^R0397]: Springback Analysis in Bending Through Finite Element Method Based Artificial Neural Networks (2013), p. 5
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 227, 233, 234
