---
type: Phenomenon
title: adhesion
description: Adhesion is the bonding or traction between two contacting surfaces at an interface, modelled as interface damage that decreases as the bond breaks.
tags:
- adhesion
- interface
- friction
- contact mechanics
- galling
- penalty contact
sources:
- id: R0075
  resource: /references/R0075.md
  title: Interface models coupling adhesion and friction
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
- id: R0473
  resource: /references/R0473.md
  title: Recent Developments and Trends in the Friction Testing for Conventional Sheet Metal Forming and Incremental Sheet Forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Adhesion is the traction or bonding between two surfaces at an interface, treated as interface damage whose intensity falls as the bond is broken. Two contacting boundaries can stick together after contact and later be separated by a decohesion law. In sheet metal forming, bonding of asperities at real contact areas contributes to friction resistance and galling.

# Key facts

### Damage modelling
- Adhesion is modelled as interface damage: it is complete when its intensity equals one and fully disrupted when its intensity equals zero. [^R0075]
- Initial adhesion is sometimes treated as a static friction coefficient that starts to decrease once sliding occurs. [^R0075]
- Adhesion can be reversible: the RCCM extension (recoverable adhesion) allows adhesion to be partly or fully recovered when contact is restored after complete separation. [^R0075]

### Penalty contact formulation
- Adhesion can be added to penalty contact and acts like a thin elastic layer between source and destination boundaries once the adhesion criterion is met. [^R0077]
- In tension the normal stress is the adhesion stiffness times the negative effective gap; in compression the penalty stiffness is always used. [^R0077]
- The shear stiffness equals a coefficient times the normal stiffness, with a default coefficient of 0.17, which can be computed from Poisson's ratio under plane strain. [^R0077]

### Sheet metal forming
- Friction has an adhesive component acting in real contact areas and a deformation component from plowing of harder tool asperities into softer sheet. [^R0473]
- Adhesion increases with forming temperature, raising the coefficient of friction. [^R0473]

# Equations
- Tensile normal stress in an active adhesive layer: $\sigma_n = -K_p d_g$, where $\sigma_n$ is the normal stress, $K_p$ is the normal (penalty) stiffness, and $d_g$ is the effective gap. [^R0077]

# Practical guidance
- No specific recommendations are given in the notes beyond the default shear stiffness coefficient of 0.17 stated above. [^R0077]

# Related concepts

- [intensity of adhesion](/plasticity/intensity-of-adhesion.md)
- [cohesive zone model](/formability_failure/cohesive-zone-model.md)
- [friction](/tribology/friction.md)
- [decohesion](/formability_failure/decohesion.md)
- [contact analysis](/process_design_simulation/contact-analysis.md)
- [ploughing](/tribology/ploughing.md)
- [coefficient of friction](/tribology/coefficient-of-friction.md)
- [real contact area](/tribology/real-contact-area.md)

[^R0075]: Interface models coupling adhesion and friction (2011), p. 2, 3, 5
[^R0077]: Structural Mechanics Module User's Guide (2017), p. 397, 398
[^R0473]: Recent Developments and Trends in the Friction Testing for Conventional Sheet Metal Forming and Incremental Sheet Forming (2020), p. 3, 4
