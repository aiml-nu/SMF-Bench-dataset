---
type: Property
title: minimum curving radius
description: The smallest radius to which a roll formed product can be curved without harmful deformation, which depends on material, section shape and tooling and is usually established by test.
tags:
- roll forming
- minimum radius
- curving
- springback
- section shape
- elongation
sources:
- id: R0490
  resource: /references/R0490.md
  title: Roll Forming Handbook
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The minimum curving radius is the smallest radius to which a roll formed product can be curved without harmful deformation. It is governed by material properties, section shape and tooling. The smallest radius usually can only be established by tests after the curving tooling is completed. [^R0490]

# Key facts

### Governing factors
- The minimum curving radius is limited by yield and ultimate strength, elongation, work hardening, compression stiffness of the section, height to thickness ratio, and sensitivity to surface marks. [^R0490]
- Thinner material gives a larger minimum curving radius because thin material is harder to compress than thick material. [^R0490]
- A larger section height gives a larger minimum curving radius. [^R0490]
- Sections with curved inside elements and no flat inside surface can be curved to a much smaller radius than sections with a flat inside surface. [^R0490]

### Height, radius and thickness relation
- The relation between height, radius and thickness is often shown as log(H/R) versus log(H/t) with a buckling boundary. [^R0490]

### Outside fiber elongation
- The theoretical outside fiber elongation during curving equals the section height divided by the neutral axis radius. For example, a 2 in deep section curved to an 11 in diameter needs over 20 percent outside elongation. [^R0490]

### Tooling
- Asymmetrical roll arrangements can give the smallest curving radius by reducing the roll spacing on one side while keeping the required bending moment. [^R0490]

# Equations
- Outside fiber elongation: $e = \frac{h}{D_n} \times 100\%$, where $e$ is the percentage elongation of the outside fiber, $h$ is the section height, and $D_n$ is the neutral axis diameter. [^R0490]

# Practical guidance
- Establish the smallest curving radius by tests after the curving tooling is completed. [^R0490]
- Consider an asymmetrical roll arrangement, reducing the roll spacing on one side while keeping the required bending moment, to achieve the smallest curving radius. [^R0490]

# Related concepts

- [curving](/plasticity/curving.md)
- [buckling](/formability_failure/buckling.md)
- [neutral axis](/plasticity/neutral-axis.md)
- [web crippling](/formability_failure/web-crippling.md)
- [springback](/springback_residual/springback.md)

[^R0490]: Roll Forming Handbook (2005), p. 14, 15, 17, 18, 19
