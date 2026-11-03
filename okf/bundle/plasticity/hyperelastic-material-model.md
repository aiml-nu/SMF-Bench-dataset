---
type: Model
title: hyperelastic material model
description: Nonlinear elastic models defined by a strain energy density, used for large strain rubber, foam and similar materials.
tags: []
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

Nonlinear elastic models defined by a strain energy density, used for large strain rubber, foam and similar materials.

# Key facts

- A hyperelastic material is defined by its strain energy density Ws, giving a nonlinear stress-strain relation instead of Hooke's law.[^R0077]
- For nearly incompressible hyperelastic materials the strain energy is split into isochoric and volumetric parts, with volumetric part Wvol = (1/2) kappa (Jel-1)^2 where kappa is the initial bulk modulus.[^R0077]
- Mixed formulation with an interpolated pressure is used to avoid locking when Poisson's ratio approaches 0.5 or bulk modulus is much larger than shear modulus.[^R0077]

# Equations

- $S=2\frac{\partial W_s}{\partial C}$ — Second Piola-Kirchhoff stress from strain energy density Ws and right Cauchy-Green tensor C.[^R0077]
- $p=-\kappa(J-1)$ — Pressure in nearly incompressible model; kappa initial bulk modulus, J volume ratio.[^R0077]

# Related concepts

- [neo-hookean model](/plasticity/neo-hookean-model.md)
- [ogden model](/plasticity/ogden-model.md)
- [mooney-rivlin model](/plasticity/mooney-rivlin-model.md)
- [locking](/process_design_simulation/locking.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 263, 268, 269
