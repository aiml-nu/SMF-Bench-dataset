---
type: Model
title: extrusion pressure and force model
description: Extrusion force is the sum of container friction, homogeneous deformation, die or dead zone friction, and shear at velocity discontinuities; empirically it is linear in ln of extrusion ratio.
tags: []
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

Extrusion force is the sum of container friction, homogeneous deformation, die or dead zone friction, and shear at velocity discontinuities; empirically it is linear in ln of extrusion ratio.

# Key facts

- Empirically, extrusion force F = a + b ln R, with a and b fitted per material and dependent on extrusion speed; force rises strongly with speed in hot extrusion.[^R0317]
- Theoretical total extrusion force is the sum of container wall friction, homogeneous deformation in the cone, friction at die or dead zone, and velocity discontinuity shear.[^R0317]
- Because flow stress in hot forming increases with strain rate, the extrusion force increases with ram velocity.[^R0317]

# Equations

- $F = F_{fc} + F_{dh} + F_{fd} + F_{ds}$ — Total extrusion force as sum of container friction, homogeneous deformation, die friction and shear at velocity discontinuities[^R0317]
- $F = a + b \ln R$ — Empirical extrusion force; a and b are material and speed dependent constants, R is extrusion ratio[^R0317]
- $p = F / A_S$ — Average ram pressure from measured force F over ram head area A_S[^R0317]
- $F = a' + b' \ln R$ — Theoretical extrusion force form with a' and b' combining flow stress and friction terms[^R0317]

# Related concepts

- [extrusion ratio](/plasticity/extrusion-ratio.md)
- [flow stress](/plasticity/flow-stress.md)
- [friction](/tribology/friction.md)

[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 347, 348, 349, 354, 355
