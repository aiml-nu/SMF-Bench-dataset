---
type: Model
title: nonlinear elastic material
description: Elastic material whose stress-strain curve is nonlinear even at infinitesimal strains, described by models such as Ramberg-Osgood, power law, hyperbolic and Duncan.
tags:
- nonlinear elasticity
- stress-strain
- ramberg-osgood
- duncan model
- tangent modulus
- secant modulus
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
Nonlinear elastic materials are elastic materials whose stress-strain relations are nonlinear even at infinitesimal strain. They differ from hyperelastic materials, which are nonlinear mainly at moderate to large strain. Their energetic soundness requires the bulk modulus to depend only on volumetric strain and the shear modulus only on shear strain.

# Key facts

### Model requirements
- The nonlinear elastic material requires the Nonlinear Structural Materials Module or the Geomechanics Module. [^R0077]
- Ramberg-Osgood model parameters are reference stress, reference strain and stress exponent n. [^R0077]
- Duncan-Selig model requires ultimate deviatoric stress and ultimate strain as parameters. [^R0077]

### Behaviour and energetic soundness
- Nonlinear elastic materials have nonlinear stress-strain relations even at infinitesimal strain, unlike hyperelastic materials which are nonlinear mainly at moderate to large strain. [^R0077]
- For energetic soundness the bulk modulus must depend only on volumetric strain and the shear modulus only on shear strain. [^R0077]

### Moduli
- Tangent moduli Gt and Kt are derivatives of stress with respect to strain, while secant moduli Gs and Ks are stress over strain; they coincide only for linear materials. [^R0077]

# Equations
- Tangent and secant shear moduli: $G_t=\frac{\partial\tau}{\partial\gamma_{el}}$ and $G_s=\frac{\tau}{\gamma_{el}}$, where $\tau$ is shear stress and $\gamma_{el}$ is elastic shear strain. [^R0077]

# Related concepts

- [linear elastic material](/plasticity/linear-elastic-material.md)
- [hyperelastic material](/plasticity/hyperelastic-material.md)
- [geometric nonlinearity](/process_design_simulation/geometric-nonlinearity.md)
- [ramberg-osgood model](/plasticity/ramberg-osgood-model.md)
- [power law material model](/plasticity/power-law-material-model.md)
- [hardin-drnevich model](/plasticity/hardin-drnevich-model.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 244, 246, 438, 439
