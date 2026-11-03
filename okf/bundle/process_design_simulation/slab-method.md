---
type: Operation
title: slab method
description: Analytical thin-slab force-balance method for flat workpieces, giving die/roll pressure, forming load and neutral plane location.
tags:
- slab method
- plane strain
- friction hill
- rolling
- neutral plane
- analytical modelling
sources:
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0580
  resource: /references/R0580.md
  title: 'Chapter 9: steadystate forming problems - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The slab method is an analytical approach that applies force balance to a thin slab element in the deformation zone. The resulting stress distribution is integrated over the die or roll contact interface to obtain contact pressure and forming load. It is applicable to flat, thin workpieces that deform approximately homogeneously through the thickness.[^R0317][^R0580]

# Key facts

### Method and pressure distribution
- The method applies force balance to a small slab element to obtain the stress distribution, then integrates contact pressure over the die-workpiece interface to get the required force.[^R0317]
- In plane strain compression with Tresca friction, contact pressure varies linearly from edge to centre, peaking at the centre.[^R0317]
- With Coulomb friction in cylinder compression, the contact pressure follows an exponential friction hill rather than a linear one.[^R0317]
- In rolling, the slab method gives a roll pressure distribution over the roll arc that is zero at the exit and has a friction-hill peak in the middle of the roll gap.[^R0317]

### Validity and limits
- The method is applicable only to flat and thin workpieces, and can include elastoplastic or viscoplastic behaviour and strain hardening.[^R0580]
- For cold sheet rolling of 0.4 mm sheet with 285 mm roll radius and 5% reduction, slab method and finite element results were almost identical.[^R0580]
- The slab method gives a stationary solution at relatively low computational cost.[^R0580]
- The method becomes invalid for very small reductions (skin pass), where deformation is not constant through the thickness.[^R0580]
- For thick slabs in hot rolling, strain is heterogeneous through the thickness, so the slab method becomes inaccurate and finite element analysis is needed.[^R0580]

# Equations
- Plane strain compression, Tresca friction, normal die stress: $\sigma_z = -\frac{2m\bar{\sigma}}{\sqrt{3}\,h}\left(\frac{l}{2}-x\right)-\frac{2}{\sqrt{3}}\bar{\sigma}$, where $m$ is the friction factor, $\bar{\sigma}$ the flow stress, $h$ the height, $l$ the width and $x$ the position.[^R0317]
- Plane strain compression force per unit width, Tresca friction: $F = \frac{2\bar{\sigma}}{\sqrt{3}}\left(\frac{m l^2}{4h} + l\right)$, where $l$ is the width and $h$ the thickness.[^R0317]
- Cylinder compression force, Tresca friction: $F = \pi \bar{\sigma} R^2\left(1+\frac{2mR}{3\sqrt{3}\,h}\right)$, where $R$ is the radius, $h$ the height and $m$ the friction factor.[^R0317]
- Neutral plane position in the roll gap: $x_n = \frac{x_e}{2}\left(1+\frac{x_e}{2\mu R}\right)$, where $x_e$ is the exit position, $\mu$ the friction coefficient and $R$ the roll radius.[^R0317]

# Related concepts

- [friction hill](/tribology/friction-hill.md)
- [tresca friction](/tribology/tresca-friction.md)
- [coulomb friction](/tribology/coulomb-friction.md)
- [flow stress](/plasticity/flow-stress.md)
- [flat rolling](/plasticity/flat-rolling.md)
- [neutral point](/plasticity/neutral-point.md)
- [rolling force](/plasticity/rolling-force.md)
- [rolling](/process_design_simulation/rolling.md)
- [finite element method](/process_design_simulation/finite-element-method.md)
- [skin pass](/process_design_simulation/skin-pass.md)

[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 217, 218, 219, 220, 221, 223, 224, 225, 229, 373, 374, 380
[^R0580]: Chapter 9: steadystate forming problems - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 2, 3, 4
