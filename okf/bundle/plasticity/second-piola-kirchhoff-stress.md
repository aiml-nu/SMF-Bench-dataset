---
type: Property
title: second piola-kirchhoff stress
description: The second Piola-Kirchhoff stress is a symmetric, material-referred stress measure paired with Green-Lagrange strain for geometrically nonlinear analysis.
tags:
- stress measures
- large deformation
- continuum mechanics
- material frame
- nonlinear analysis
aliases:
- second piola kirchhoff stress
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
The second Piola-Kirchhoff stress is a stress measure defined along material directions in a deforming body. It is referred to the material (Lagrangian) configuration and is symmetric. It is paired with Green-Lagrange strain and is used as the stress in geometrically nonlinear analysis [^R0077].

# Key facts

### Use and definition
- It replaces the stress measure when geometric nonlinearity is enabled [^R0077].
- It is obtained by transforming the Cauchy stress into the material (Lagrangian) frame and is used with the material strain to solve nonlinear solid mechanics problems [^R0077].
- It has both force and area in the material configuration and is symmetric [^R0077].

### Comparison with other stress measures
- The Cauchy stress components change under pure rotation and can become a full tensor with normal and shear parts, which is often not desired for oriented materials such as fiber composites [^R0077].
- The first Piola-Kirchhoff stress is an unsymmetric tensor and is less convenient [^R0077].
- The Kirchhoff stress is the Cauchy stress scaled by the volume change [^R0077].

### Behaviour in a bent cantilever
- In a bent cantilever, the global xx Cauchy stress decreases with deflection, while the second Piola-Kirchhoff stress keeps the same through-thickness distribution along the beam, even when deformed [^R0077].

# Equations
- $S = 2\,\partial W_s / \partial C$, where $S$ is the second Piola-Kirchhoff stress, $W_s$ is the strain energy density, and $C$ is the right Cauchy-Green tensor [^R0077].

# Related concepts

- [green-lagrange strain](/plasticity/green-lagrange-strain.md)
- [geometric nonlinearity](/process_design_simulation/geometric-nonlinearity.md)
- [cauchy stress](/plasticity/cauchy-stress.md)
- [stress measures](/plasticity/stress-measures.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 20, 130, 131, 132, 222, 242
