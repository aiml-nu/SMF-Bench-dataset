---
type: Equation
title: capstan equation
description: The capstan equation relates the tensions on either end of a sheet or rope wrapped over a curved surface to the friction coefficient and wrap angle, and underlies tension estimates in stretch forming and bending-under-tension analysis.
tags:
- capstan equation
- friction
- wrap angle
- stretch forming
- bending under tension
- tension
aliases:
- pulley equation
sources:
- id: R0151
  resource: /references/R0151.md
  title: Sheet Metal Forming (2.810 lecture 6)
- id: R0457
  resource: /references/R0457.md
  title: Application of the bending-under-tension friction test to coated sheet steels
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The capstan relation links the tensions on the two sides of a contact arc over a curved surface to the friction coefficient and the wrap angle. It is used to estimate tension in stretch forming and serves as the base for analysing bending under tension. The pulley-type form assumes uniform pressure over the arc of contact and ignores bending.

# Key facts

### Stretch forming example
- In a stretch forming example with 1 mm sheet and friction coefficient 0.1, tension rises from 284 kN/m at A to 292 kN/m at B and 323 kN/m at C through the capstan relation.[^R0151]
- The stretch forming check compares the required tension at the grips with the maximum allowable force of 381 kN/m for the sheet material.[^R0151]

### Assumptions and limits
- The pulley equation assumes a uniform pressure distribution over the arc of contact and ignores bending; pressure peaks at roll entry and exit are not captured.[^R0457]

### Bending under tension
- Adjusting the pulling force to remove bending forces (F1 minus Fb) makes the bending-under-tension friction equation similar in form to the pulley equation.[^R0457]

# Equations
- $T_{load}=T_{hold}\exp(\mu\theta)$, where $T_{load}$ is the load-side tension, $T_{hold}$ is the hold-side tension, $\mu$ is the friction coefficient and $\theta$ is the wrap angle in radians.[^R0151]
- $\mu=\frac{1}{\theta}\ln\left(\frac{F_1}{F_2}\right)$, where $F_1$ is the pulling force, $F_2$ is the back force and $\theta$ is the wrap angle in radians (standard pulley form).[^R0457]
- $F_1-F_2=F_f+F_b$, where $F_1$ is the pulling force, $F_2$ is the back force, $F_f$ is the sliding friction force and $F_b$ is the bending force.[^R0457]

# Practical guidance
- Check the required grip tension against the maximum allowable force for the sheet material, as in the stretch forming example.[^R0151]

# Related concepts

- [friction](/tribology/friction.md)
- [stretch forming](/plasticity/stretch-forming.md)
- [lubrication](/tribology/lubrication.md)
- [friction coefficient](/tribology/friction-coefficient.md)
- [bending-under-tension friction test](/testing_characterisation/bending-under-tension-friction-test.md)
- [bending force](/tooling_equipment/bending-force.md)

[^R0151]: Sheet Metal Forming (2.810 lecture 6) (2015), p. 68, 69
[^R0457]: Application of the bending-under-tension friction test to coated sheet steels (1992), p. 2, 3, 6, 8
