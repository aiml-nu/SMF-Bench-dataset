---
type: Material
title: hyperelastic material
description: A large-strain elastic material model in which stresses are derived from a strain energy density function, used for rubber, polymers and soft tissue.
tags:
- hyperelastic
- large strain
- strain energy
- rubber
- nonlinear material
- elasticity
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
A hyperelastic material is a large-strain elastic material model whose stresses are computed from a strain energy density function. It is often used for rubber and biological tissue. Including a hyperelastic material makes all studies geometrically nonlinear [^R0077].

# Key facts
- In hyperelastic materials the stresses are computed from a strain energy density function [^R0077].
- Hyperelastic materials are often used for rubber and biological tissue and are available in the Solid Mechanics and Membrane interfaces [^R0077].
- When a hyperelastic material is included, all studies are geometrically nonlinear and the Include geometric nonlinearity option cannot be cleared [^R0077].

### Available models
- Neo-Hookean, St Venant-Kirchhoff, Mooney-Rivlin (two, five or nine parameters), Yeoh, Ogden, Arruda-Boyce, Gent, Blatz-Ko and Varga [^R0077].

### Nearly incompressible models
- Nearly incompressible hyperelastic models use an extra pressure unknown and require an initial bulk modulus kappa to be entered [^R0077].

# Practical guidance
- Expect geometric nonlinearity in every study once a hyperelastic material is used, since the geometric nonlinearity option cannot be turned off [^R0077].
- For nearly incompressible models, enter an initial bulk modulus kappa and account for the extra pressure unknown [^R0077].

# Related concepts

- [geometric nonlinearity](/process_design_simulation/geometric-nonlinearity.md)
- [nonlinear elastic material](/plasticity/nonlinear-elastic-material.md)
- [linear elastic material](/plasticity/linear-elastic-material.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 21, 442, 443, 444
