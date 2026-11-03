---
type: Model
title: stress tensor
description: Nine-component description of the stress state at a point, reducing to six independent components by moment equilibrium.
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

Nine-component description of the stress state at a point, reducing to six independent components by moment equilibrium.

# Key facts

- The general stress state at a point is described by nine stress components forming the stress tensor; force equilibrium (no rotation of the volume element) requires shear stress pairs to be equal, reducing the number of independent components from nine to six.[^R0317]
- In the index notation, the first index gives the face (normal direction) on which the stress acts and the second index gives the direction of the stress component; identical indices denote normal stress and different indices denote shear stress.[^R0317]

# Equations

- $\sigma_{ij}=\begin{pmatrix}\sigma_{xx}&\sigma_{xy}&\sigma_{xz}\\\sigma_{yx}&\sigma_{yy}&\sigma_{yz}\\\sigma_{zx}&\sigma_{zy}&\sigma_{zz}\end{pmatrix}$ — Cauchy stress tensor; sigma_ij is the stress component on the face with normal i acting in direction j[^R0317]

# Related concepts

- [principal stress](/plasticity/principal-stress.md)
- [plane stress](/plasticity/plane-stress.md)
- [deviatoric stress](/plasticity/deviatoric-stress.md)

[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 67
