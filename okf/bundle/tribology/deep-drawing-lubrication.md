---
type: Operation
title: deep drawing lubrication
description: Lubrication requirements and film behaviour at the blank/die, hold-down ring, die corner, punch and punch head interfaces in cup deep drawing.
tags:
- deep drawing
- lubrication
- die corner
- hold-down ring
- film thickness
- sheet metal
sources:
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Deep drawing lubrication concerns the films at the critical interfaces of cup deep drawing: blank/die and blank/hold-down ring, the blank/die corner, and blank/punch and punch head. Deep drawing and ironing require careful lubrication, whereas bending is usually unlubricated and shallow drawing has modest lubricant requirements. [^R0455][^R0456]

# Key facts
### Blank/die and hold-down ring interfaces
- Lubricant is squeezed out of these interfaces as the tooling closes, and the residual film is wiped inward as drawing starts. [^R0455][^R0456]
- Relatively thick films are likely maintained. [^R0455] The second source states that thick films are maintained specifically for liquid lubricants. [^R0456]
- Solid lubricant conditions at the blank/die and hold-down ring are relatively mild, so film thickness changes little during drawing. [^R0455]

### Blank/die corner
- Film thickness can be estimated from a foil bearing analogy, h/R = 1.405 (mu U/T)^(2/3), where T is strip tension per unit width. [^R0455][^R0456]
- Film thickness increases with lubricant viscosity and surface speed, and decreases with strip tension. [^R0456]

# Equations
- Die corner film thickness (Blok foil bearing analogy): $\frac{h}{R} = 1.405\left(\frac{\mu U}{T}\right)^{2/3}$, where $h$ is film thickness, $R$ is die corner radius, $\mu$ is lubricant viscosity, $U$ is surface velocity and $T$ is strip tension per unit width. [^R0455][^R0456]
- Squeeze film time from $h_0$ to $h$ under load $W$: $t = \frac{\pi\mu(D_2^4-2D_1D_2^3+2D_1^3D_2-D_1^4)}{64W}\left(\frac{1}{h^2}-\frac{1}{h_0^2}\right)$, where $\mu$ is viscosity and $D_1$, $D_2$ are the inner and outer diameters of the interface. [^R0455]

# Practical guidance
- Deep drawing and ironing need careful lubrication, while bending is usually unlubricated and shallow drawing has modest lubricant requirements. [^R0455][^R0456]

# Related concepts

- [thick film lubrication](/tribology/thick-film-lubrication.md)
- [blank holder force](/tooling_equipment/blank-holder-force.md)
- [ironing lubrication](/tribology/ironing-lubrication.md)
- [ironing](/plasticity/wall-ironing.md)

[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 172, 173, 174
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 167, 168, 169
