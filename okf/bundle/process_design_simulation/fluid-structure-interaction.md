---
type: Phenomenon
title: fluid-structure interaction
description: Two-way or one-way coupling between a deformable solid and a fluid, using an ALE formulation at fluid-solid boundaries.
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

Two-way or one-way coupling between a deformable solid and a fluid, using an ALE formulation at fluid-solid boundaries.

# Key facts

- The fluid-structure interaction interface uses an arbitrary Lagrangian-Eulerian method to combine Eulerian fluid flow with Lagrangian solid mechanics.[^R0077]
- The fluid load on the solid is the negative of the reaction force on the fluid, computed from pressure and viscous stress over the boundary normal.[^R0077]
- One-way coupled formulations sequentially solve fluid flow, then solid displacement, and are cheaper but valid only for small solid displacements and rates.[^R0077]
- The fixed geometry variant assumes solid displacements are small enough that the fluid domain geometry stays fixed.[^R0077]

# Related concepts

- [geometric nonlinearity](/process_design_simulation/geometric-nonlinearity.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 836, 838, 840, 841
