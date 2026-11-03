---
type: Phenomenon
title: bending under tension
description: Combined bending and tension in sheet forming, where tension and moment interact non-linearly and strongly influence localized deformation, as in incremental sheet forming.
tags:
- bending
- tension
- incremental sheet forming
- plastic bending
- moment capacity
- fracture
sources:
- id: R0405
  resource: /references/R0405.md
  title: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.)
- id: R0557
  resource: /references/R0557.md
  title: 10 Combined bending and tension of she - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Bending under tension describes a sheet bent over a former while simultaneously carrying tension, as occurs when a moving tool repeatedly bends and unbends the sheet in incremental sheet forming (ISF). The combined moment and tension interact non-linearly, so the order in which they are applied can affect the result. This interaction strongly influences localized deformation.

# Key facts

### Strain and speed effects
- A small amount of bending is enough to cause significant uniform strains under bending under tension [^R0405].
- An excessively fast bending speed produces a very strong pulling force, which quickly reduces the maximum elongation [^R0405].

### Fracture location
- Fractures in SPIF tend to start on the outside of the wall at the boundary between contact and non-contact regions, according to hydrostatic stress analysis [^R0405].

### Non-linearity and load order
- Because plastic bending analysis is non-linear, the order in which tension and moment are applied may influence the final result [^R0557].
- For an elastic, perfectly plastic sheet, applying tension after elastic bending reduces the moment from its elastic value M0 to zero as tension rises to the yield tension Ty = S t [^R0557].
- For a rigid, perfectly plastic sheet under tension T, the bending moment capacity falls to Mp(1 - (T/Ty)^2), where Mp is the plastic moment without tension; the sign of tension does not matter [^R0557].

# Equations
- Yield tension: $T_y = S\,t$, where $T_y$ is the fully plastic tension, $S$ is the plane strain yield stress and $t$ is the sheet thickness [^R0557].
- Moment capacity under tension: $M = M_p\left[1-\left(\frac{T}{T_y}\right)^2\right]$, where $M$ is the moment capacity, $M_p$ is the plastic moment without tension, $T$ is the applied tension and $T_y$ is the yield tension; this applies to a rigid, perfectly plastic sheet [^R0557].

# Related concepts

- [through thickness shear](/formability_failure/through-thickness-shear.md)
- [membrane strain](/formability_failure/membrane-strain.md)
- [incremental sheet forming](/process_design_simulation/incremental-sheet-forming.md)
- [springback](/springback_residual/springback.md)
- [plastic moment](/plasticity/plastic-moment.md)
- [yield tension](/plasticity/yield-tension.md)
- [bending moment](/springback_residual/bending-moment.md)

[^R0405]: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.) (2023), p. 129
[^R0557]: 10 Combined bending and tension of she - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 1, 2, 3, 4, 10
