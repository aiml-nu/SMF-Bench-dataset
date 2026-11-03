---
type: Test Method
title: cylinder compression
description: Axial compression of a cylindrical specimen between platens or dies to obtain flow curves to large strains, where friction causes barreling.
tags:
- cylinder compression
- flow curve
- friction
- barreling
- large strain
- formability testing
sources:
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Cylinder compression is the axial compression of a cylindrical specimen between platens or dies, used to determine flow curves. Because compression has no instability, it can reach much larger plastic strains than tensile testing without necking. Friction between the specimen and the dies causes barreling and inhomogeneous deformation.

# Key facts

### Specimen geometry
- Cylinder specimens with initial height 1 to 2 times the diameter are typical; heights above twice the diameter tend to buckle sideways at midheight [^R0317]
- A slender cylinder with aspect ratio 1.5 to 2 is recommended to limit friction effects [^R0317]
- A height-to-diameter ratio is specified for the test [^R0317]

### Strain range and stability
- Cylinder compression has no instability, so much larger plastic strains can be reached than in tensile testing [^R0317]

### Friction effects
- Friction causes barreling and inhomogeneous deformation [^R0317]
- High friction makes the standard flow stress formulas inaccurate [^R0317]
- Reduced friction gives more homogeneous deformation [^R0317]

### Flow stress determination
- Cylinder compression is a technological test in which the flow curve is obtained from the load-stroke curve [^R0317]
- For a frictionless test the true flow stress equals force divided by the true contact area, which grows exponentially with strain [^R0317]

# Equations
- $\sigma=\frac{F}{A}$, where $\sigma$ is the true flow stress and $F$ is the compressive force [^R0317]
- $A=A_0e^{\varepsilon}$, where $A$ is the true contact area, $A_0$ the initial area and $\varepsilon$ the true strain [^R0317]
- $\varepsilon=\ln\frac{h_0}{h}$, where $h_0$ is the initial height and $h$ the current height [^R0317]

# Practical guidance
- Use low friction or a slender cylinder with aspect ratio 1.5 to 2 so that the standard flow stress formulas remain accurate [^R0317]
- Keep initial height between 1 and 2 times the diameter to avoid sideways buckling at midheight [^R0317]

# Related concepts

- [barreling](/quality_defects/barreling.md)
- [friction](/tribology/friction.md)
- [flow curve](/hardening_microstructure/flow-curve.md)
- [constitutive equation](/hardening_microstructure/constitutive-equation.md)

[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 105, 119, 120, 121, 466, 467
