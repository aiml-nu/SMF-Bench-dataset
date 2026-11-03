---
type: Model
title: stribeck curve
description: The Stribeck curve plots friction coefficient against a lubrication parameter (Hersey parameter H or sliding velocity), showing boundary, mixed and hydrodynamic/full-film regimes and how its position shifts with pressure and roughness.
tags:
- friction
- stribeck curve
- lubrication regimes
- hersey parameter
- boundary lubrication
- roughness
sources:
- id: R0028
  resource: /references/R0028.md
  title: 'Characterization and Modeling of Friction and Wear: An Overview'
- id: R0029
  resource: /references/R0029.md
  title: 'Interface modeling: friction and wear'
- id: R0459
  resource: /references/R0459.md
  title: Tribology of flat contacts and its application in deep drawing
- id: R0470
  resource: /references/R0470.md
  title: 'Multi-scale friction modeling for sheet metal forming: The mixed lubrication regime'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Stribeck curve describes how the coefficient of friction in lubricated contacts varies with a lubrication parameter, most often the Hersey parameter H = ηV/P, or sliding velocity. It is S-shaped and separates boundary, mixed and hydrodynamic (full-film) lubrication. Its position is usually given by transition points H1 and H0 or by a midpoint HC. [^R0459][^R0470][^R0029]

# Key facts

### Regimes
- Boundary lubrication: asperities carry the full load. [^R0459][^R0029]
- Mixed lubrication: load is shared between asperities and lubricant. [^R0459][^R0029]
- Hydrodynamic or full-film lubrication: lubricant carries the full load, and friction is due to lubricant shear. [^R0459][^R0029]
- Transition points H1 (boundary to mixed) and H0 (mixed to hydrodynamic) are determined from a tanh fit because the curve shape is not always constant. [^R0459]
- The friction coefficient in the generated curve lies between about 0.15 and 0.04 across the S-shape. [^R0470]
- Hydrodynamic lubrication for normal sliders typically starts at H about 1e-7 m. [^R0459]
- At boundary lubrication ideal models give constant friction, but measured curves often rise slightly as H decreases. [^R0459]

### Position and shift
- Position can be expressed by any locating parameter, such as H0, H1 or the midpoint HC. [^R0459]
- Roughness: the midpoint HC is proportional to the square of roughness height (fitted log-log slope 1.96). Increasing roughness shifts the curve right without much changing its shape or height. [^R0459]
- Pressure, flat contacts: the curve position hardly depends on pressure. [^R0459]
- Pressure, concentrated contacts: plotted against ηV/P, the curve shifts left with increasing pressure. [^R0459]
- Pressure, steel: the shift is small; for aluminium it is large. Higher normal pressure shifts the curve in H. [^R0459]
- For uncoated steel, midpoint HC shows little scatter and shifts slightly left with pressure, except for material ST21. [^R0459]
- For anodised aluminium, friction at 200 mm/s decreases with increasing pressure, whereas for as-received aluminium it increases; the strong shift can bring friction close to hydrodynamic lubrication. [^R0459]
- Flattening of aluminium asperities shifts the curve to smaller H, affecting the boundary-mixed transition more than the mixed-hydrodynamic transition. [^R0459]
- Transition points shift to lower lubrication number L for increasing mean pressure. [^R0470]
- Increasing the contact length of the lubrication zone shifts transition points horizontally, because lubricant load-carrying capacity increases. [^R0470]
- The width of the mixed region (transition points) is more sensitive to scatter than the midpoint HC. [^R0459]

### Velocity dependence
- Friction varies with sliding velocity in lubricated contacts; the curve is named after Stribeck, who studied it in the early twentieth century. [^R0029]
- Steady-state friction-velocity behaviour: friction first decreases to a minimum (velocity weakening) and then increases (velocity strengthening). [^R0028]
- In lubricated sliding, velocity weakening arises from the initial buildup of hydrodynamic pressure, and velocity strengthening is attributed to viscous shear of the film; the same behaviour is seen in dry friction. [^R0028]
- The curve shape depends on normal creep (time evolution of adhesion), surface topography, and asperity tangential stiffness and inertia. [^R0028]

# Equations
- $H = \eta V / P$, where $H$ is the Hersey parameter, $\eta$ the lubricant dynamic viscosity, $V$ the sliding speed and $P$ the average macroscopic contact pressure. [^R0459]

# Practical guidance
- Locate the curve using transition points H1 and H0 (from a tanh fit) or the midpoint HC, since the shape is not always constant. [^R0459]

# Related concepts

- [mixed lubrication](/tribology/mixed-lubrication.md)
- [boundary lubrication](/tribology/boundary-lubrication.md)
- [coefficient of friction](/tribology/coefficient-of-friction.md)
- [hydrodynamic lubrication](/tribology/hydrodynamic-lubrication.md)
- [friction lag](/tribology/friction-lag.md)
- [gross sliding](/tribology/gross-sliding.md)
- [asperity](/tribology/asperity.md)
- [friction](/tribology/friction.md)
- [full-film lubrication](/tribology/full-film-lubrication.md)
- [stribeck friction model](/tribology/stribeck-friction-model.md)
- [roughness](/tribology/roughness.md)
- [surface roughness](/quality_defects/surface-roughness.md)

[^R0028]: Characterization and Modeling of Friction and Wear: An Overview (2011), p. 3, 4
[^R0029]: Interface modeling: friction and wear (2009), p. 19, 20
[^R0459]: Tribology of flat contacts and its application in deep drawing (1997), p. 17, 18, 19, 54, 55, 61, 64, 72, 76, 119, 120, 127, 128, 137, 143, 144
[^R0470]: Multi-scale friction modeling for sheet metal forming: The mixed lubrication regime (2015), p. 11
