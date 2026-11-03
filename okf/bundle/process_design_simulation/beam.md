---
type: Model
title: beam
description: Slender structure described by cross-section properties, using Euler-Bernoulli or Timoshenko theory.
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

Slender structure described by cross-section properties, using Euler-Bernoulli or Timoshenko theory.

# Key facts

- Beams carry forces and moments in any direction and can model reinforcements in solids and shells as well as lattice structures.[^R0077]
- Beam bending uses cubic Hermitian shape functions that give exact beam solutions when distributed loads do not vary with position.[^R0077]
- Timoshenko beam shape functions are modified by a shear flexibility ratio Phi, which depends on Young's modulus, shear modulus, inertia, shear correction factor and cross-section area.[^R0077]
- Temperature is assumed to vary linearly across the beam cross section, giving thermal strain from center-line temperature and gradients.[^R0077]

# Equations

- $\Phi_2 = \frac{12 E I_{zz}}{G \kappa_y A L^2}$ — Shear flexibility ratio for bending in local y direction; E Young's modulus, I moment of inertia, G shear modulus, kappa shear correction factor, A area, L element length[^R0077]
- $G = \frac{E}{2(1+\nu)}$ — Shear modulus from Young's modulus E and Poisson's ratio nu[^R0077]

# Related concepts

- [geometric nonlinearity](/process_design_simulation/geometric-nonlinearity.md)
- [thermal strain](/rate_temperature/thermal-strain.md)
- [beam cross section](/process_design_simulation/beam-cross-section.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 690, 694, 695, 700
