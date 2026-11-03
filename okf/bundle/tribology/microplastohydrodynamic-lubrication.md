---
type: Phenomenon
title: micro-plasto-hydrodynamic lubrication
description: A lubrication mechanism in which oil trapped in micrometre-scale surface pockets is pressurised during plastic deformation and pushed into asperity contacts, reducing friction.
tags:
- lubrication
- friction
- sheet metal forming
- surface pockets
- mplhd
- micro-roughening
aliases:
- microplasto hydrodynamic lubrication
- microplastohydrodynamic lubrication
sources:
- id: R0458
  resource: /references/R0458.md
  title: Direct Observation of Contact Behaviour to Interpret the Pressure Dependence of the Coefficient of Friction in Sheet Metal Forming
- id: R0466
  resource: /references/R0466.md
  title: Effects of die surface patterning on lubrication in strip drawing
- id: R0468
  resource: /references/R0468.md
  title: Environmentally benign tribo-systems for metal forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Microplastohydrodynamic lubrication (MPHDL) is a lubrication mechanism in which lubricant trapped in micrometre-scale surface pockets is pressurised and pushed out to lubricate asperity contacts during plastic deformation. It is a high-pressure regime in which trapped oil permeates into the real contact zone and micro-roughening occurs, further lowering the friction coefficient. [^R0466][^R0468][^R0458]

# Key facts

### Formation and pocket geometry
- Differential yielding of the workpiece traps oil in surface pockets; the trapped lubricant cannot keep up with surface extension, so boundary contact increases. [^R0466]
- Pocket size for microplastohydrodynamic lubrication is on a micrometre scale. [^R0466]
- The threshold reduction for lubricant escape strongly depends on the slope of the pocket wall; steep walls, as in laser-textured sheets, do not allow MPHDL. [^R0468]

### Operating conditions
- Lubricant escape from pockets depends on the degree of reduction, drawing speed and lubricant viscosity. [^R0468]
- At high pressure (above about 59 MPa for specimen A and 51 MPa for specimen B), the bright real contact zones suddenly turn dull, suggesting micro-roughening, and lubricant permeates into the real contact zone. [^R0458]

### Friction effect and evidence
- When lubricant permeates the contact, the friction coefficient on the contact area is lower than the boundary value, modelled with a permeation factor beta; at 72 MPa beta was about 0.74 (specimen A) and 0.71 (specimen B). [^R0458]
- Grooves oriented perpendicular to the drawing direction reduced friction, attributed to lubricant reservoirs inducing this mechanism. [^R0466]
- MPHDL was first proposed by Mizuno and Okamoto and verified by direct observation through a transparent die in strip drawing of aluminium. [^R0468]

# Equations
- $\beta$: permeation factor scaling the friction coefficient on the contact area relative to the boundary value (reported values about 0.74 for specimen A and 0.71 for specimen B at 72 MPa). [^R0458]

# Practical guidance
- Use surface textures with gentle pocket wall slopes rather than steep walls, since steep walls do not allow MPHDL. [^R0468]
- Perpendicular-to-drawing-direction grooves can act as lubricant reservoirs that reduce friction. [^R0466]

# Related concepts

- [lubricant pocket](/tribology/lubricant-pocket.md)
- [coefficient of friction](/tribology/coefficient-of-friction.md)
- [surface texturing](/tribology/surface-texturing.md)
- [hydrostatic-boundary lubrication](/tribology/hydrostatic-boundary-lubrication.md)
- [mixed lubrication](/tribology/mixed-lubrication.md)
- [plastohydrodynamic lubrication](/tribology/plastohydrodynamic-lubrication.md)

[^R0458]: Direct Observation of Contact Behaviour to Interpret the Pressure Dependence of the Coefficient of Friction in Sheet Metal Forming (1995), p. 4, 5
[^R0466]: Effects of die surface patterning on lubrication in strip drawing (2009), p. 2, 5, 6
[^R0468]: Environmentally benign tribo-systems for metal forming (2010), p. 16
