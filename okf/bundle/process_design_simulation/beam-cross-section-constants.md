---
type: Property
title: beam cross section constants
description: Geometric section properties such as area, second moments of area, shear centre offsets, shear factors and torsional constant that represent a beam cross section in a structural model.
tags:
- beam
- cross section
- section properties
- moment of inertia
- shear correction factor
- timoshenko
sources:
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Beam cross section constants are the geometric section properties used by beam theory to represent a cross section in a structural model. They include area, second moments of area, torsional constant, shear centre offsets and shear factors. The set of required constants depends on the cross section shape and on whether the beam is modelled as Euler-Bernoulli or Timoshenko.

# Key facts

### Required constants
- For a box or circular section the beam model requires area A, moment of inertia Izz, and for 3D beams also Iyy, torsional constant J, shear centre offsets ey and ez, and shear factors kappa and mu in both local directions. [^R0077]
- The default basic section properties in the beam interface correspond to a circular cross section with a diameter of 0.1 m. [^R0077]

### Shear factors
- The max shear stress factor is the ratio of peak shear stress to average shear stress over the cross section. [^R0077]
- The shear correction factor kappa is used only for Timoshenko beams, which account for shear deformation; Euler-Bernoulli beams neglect it. [^R0077][^R0077]

### Orientation
- For square or circular solid or tubular sections the area moments of inertia are equal in all directions, so orientation matters only for local results such as bending moments and shear forces. [^R0077]

# Equations
- Thermal strain: $\varepsilon_{th}=\alpha\left(T-T_{ref}\right)$, where $\alpha$ is the coefficient of thermal expansion, $T$ the temperature and $T_{ref}$ the strain-free reference temperature. [^R0077]
- Hygroscopic swelling strain: $\varepsilon_{hs}=\beta_h\left(c_{mo}-c_{mo,ref}\right)$, where $\beta_h$ is the swelling coefficient, $c_{mo}$ the moisture concentration and $c_{mo,ref}$ the strain-free reference concentration. [^R0077]

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 719, 727, 728, 733, 734
